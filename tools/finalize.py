#!/usr/bin/env python3
"""Finalize a per-domain Hunter run: merge results, update state, write reports."""

import argparse
import json
import os
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
HUNTER_DIR = None
STATE_DIR = None
RUN_DIR = None

DOM_OK = {"CONFIRMED", "FLOW_ONLY", "NO_FINDING"}
MSG_OK = {"CONFIRMED", "SIGNAL_ONLY", "NO_FINDING"}
MAX_LISTED = 100
MAX_ERROR_ATTEMPTS = max(1, int(os.environ.get("HUNTER_MAX_ERROR_ATTEMPTS", "2")))


def iso_utc(epoch=None):
    dt = datetime.fromtimestamp(time.time() if epoch is None else epoch, tz=timezone.utc)
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def read_lines(path):
    try:
        return [ln.strip() for ln in path.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
    except FileNotFoundError:
        return []


def read_json(path, fallback):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data
    except Exception:
        return fallback


def write_atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def write_json(path, data):
    write_atomic(path, json.dumps(data, indent=2) + "\n")


def clean(value):
    return " ".join(str(value if value is not None else "").replace("\r", " ").replace("\n", " ").split())


def code(value, limit=300):
    s = clean(value)
    if len(s) > limit:
        s = s[: limit - 1] + "…"
    return "`" + s.replace("`", "'") + "`"


def cell(value, limit=200):
    s = clean(value)
    if len(s) > limit:
        s = s[: limit - 1] + "…"
    return s.replace("|", "\\|")


def parse_time(raw):
    if not raw:
        return None
    s = str(raw).strip()
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return None


def format_duration(start, end):
    if not start or not end:
        return "unknown"
    secs = max(0, int((end - start).total_seconds()))
    h, rem = divmod(secs, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}h {m}m {s}s"
    if m:
        return f"{m}m {s}s"
    return f"{s}s"


def merge_ordered(base_lines, tested_set, submitted):
    out = []
    seen = set()
    for url in base_lines:
        if url in tested_set and url not in seen:
            out.append(url)
            seen.add(url)
    for url in submitted:
        if url in tested_set and url not in seen:
            out.append(url)
            seen.add(url)
    for url in sorted(tested_set - seen):
        out.append(url)
        seen.add(url)
    return out


def observed_request_path(value):
    raw = str(value or "").strip()
    if not raw:
        return ""
    try:
        parts = urlsplit(raw)
        if parts.scheme or raw.startswith("//"):
            return parts.path or ""
    except Exception:
        pass
    return raw.split("?", 1)[0].split("#", 1)[0]


def is_qualified_cspt(finding):
    if not isinstance(finding, dict):
        return False
    ftype = str(finding.get("type") or "")
    if not ftype.startswith("CSPT"):
        return False
    evidence = finding.get("evidence") if isinstance(finding.get("evidence"), dict) else {}
    taint = str(evidence.get("taint") or "")
    marker = str(evidence.get("marker") or "")
    sink = str(finding.get("sink") or "")
    if not marker or taint not in ("marker", "variant", "driver-marker"):
        return False
    if not re.match(r"^request path:\s*(POST|PUT|PATCH|DELETE)\b", sink, re.I):
        return False
    path = observed_request_path(evidence.get("value"))
    return bool(path and marker in path)


def dom_is_confirmed(finding):
    if not isinstance(finding, dict):
        return False
    ftype = str(finding.get("type") or "")
    execution = finding.get("execution") or {}
    # CSPT counts only when the runtime canary marker reached the path of a
    # state-changing API request. Unverified flow-only CSPT stays unconfirmed.
    if ftype.startswith("CSPT"):
        return is_qualified_cspt(finding)
    return isinstance(execution, dict) and execution.get("status") == "confirmed"


def extract_dom_confirmed(url, result):
    items = []
    findings = result.get("findings") if isinstance(result, dict) else None
    if not isinstance(findings, list):
        return items
    for f in findings:
        if not dom_is_confirmed(f):
            continue
        route = clean(f.get("route") or url)
        ftype = clean(f.get("type") or "DOM finding")
        execution = f.get("execution") if isinstance(f.get("execution"), dict) else {}
        evidence_obj = f.get("evidence") if isinstance(f.get("evidence"), dict) else {}

        if ftype.startswith("CSPT"):
            confirmation = "Confirmed (runtime canary marker reached a state-changing JSON API request path; server-side impact not verified)"
            status = "confirmed"
            verdict = ""
        else:
            status = clean(execution.get("status") or "confirmed")
            verdict = clean(execution.get("verdict") or "")
            confirmation = f"Confirmed (DOM XSS execution probe status: {status}"
            if verdict:
                confirmation += f"; verdict: {verdict}"
            confirmation += ")"

        evidence_parts = []
        if execution.get("method"):
            evidence_parts.append("method: " + clean(execution.get("method")))
        if execution.get("payload"):
            evidence_parts.append("payload: " + code(execution.get("payload"), 240))
        if execution.get("reason"):
            evidence_parts.append("probe reason: " + clean(execution.get("reason"))[:300])
        attempts = execution.get("attempts") if isinstance(execution.get("attempts"), list) else []
        confirmed_attempts = [a for a in attempts if isinstance(a, dict) and a.get("confirmed")]
        if confirmed_attempts:
            a = confirmed_attempts[0]
            parts = [
                "kind=" + clean(a.get("kind") or ""),
                "sourceRead=" + str(bool(a.get("sourceRead"))),
                "reachedSink=" + str(bool(a.get("reachedSink"))),
                "rawPayloadInSink=" + str(bool(a.get("rawPayloadInSink"))),
            ]
            if a.get("csp"):
                parts.append("csp=" + clean(a.get("csp"))[:160])
            evidence_parts.append("confirmed attempt: " + ", ".join(parts))
        if evidence_obj.get("value"):
            evidence_parts.append("observed value: " + code(evidence_obj.get("value"), 240))
        if ftype.startswith("CSPT"):
            if evidence_obj.get("taint"):
                evidence_parts.append("taint: " + clean(evidence_obj.get("taint")))
            if evidence_obj.get("marker"):
                evidence_parts.append("marker: " + clean(evidence_obj.get("marker")))
        if f.get("confidence"):
            evidence_parts.append("confidence: " + clean(f.get("confidence")))

        items.append({
            "scanner": "DOM Hunter",
            "url": route or clean(url),
            "submitted_url": url,
            "type": ftype,
            "source": clean(f.get("source") or ""),
            "sink": clean(f.get("sink") or ""),
            "confirmation": confirmation,
            "evidence": "; ".join(evidence_parts) if evidence_parts else "See DOM Hunter run artifact for details.",
            "key": ("dom", route or url, ftype, clean(f.get("source") or ""), clean(f.get("sink") or "")),
        })
    return items


def extract_msg_confirmed(url, result):
    items = []
    if not isinstance(result, dict):
        return items
    flows = result.get("uniqueFlows")
    if not isinstance(flows, list) or not flows:
        flows = result.get("uniqueConfirmed")
    if not isinstance(flows, list):
        return items
    for f in flows:
        if not isinstance(f, dict):
            continue
        # Defensive restatement of the strict confirmation rule.
        if f.get("executed") is not True or f.get("selfExecuted") is True:
            continue
        sink_value = f.get("sinkValue")
        if not isinstance(sink_value, str) or not sink_value:
            continue
        route = clean(f.get("route") or url)
        ftype = clean(f.get("type") or "postMessage DOM XSS")
        evidence_parts = []
        if f.get("source"):
            evidence_parts.append("source: " + code(f.get("source"), 160))
        if f.get("sink"):
            evidence_parts.append("sink: " + code(f.get("sink"), 160))
        if f.get("probeType"):
            evidence_parts.append("probe type: " + code(f.get("probeType"), 80))
        if f.get("probeChannel"):
            evidence_parts.append("channel: " + code(f.get("probeChannel"), 80))
        if f.get("messageOrigin"):
            evidence_parts.append("messageOrigin: " + code(f.get("messageOrigin"), 160))
        if f.get("guard") and isinstance(f.get("guard"), dict) and f["guard"].get("handler"):
            evidence_parts.append("handler: " + code(f["guard"].get("handler"), 160))
        evidence_parts.append("executed token present in sinkValue: " + code(sink_value, 240))
        items.append({
            "scanner": "MSG Hunter",
            "url": route or clean(url),
            "submitted_url": url,
            "type": ftype,
            "source": clean(f.get("source") or ""),
            "sink": clean(f.get("sink") or ""),
            "confirmation": "Confirmed (executed=true, selfExecuted=false, non-empty sinkValue)",
            "evidence": "; ".join(evidence_parts),
            "key": (
                "msg", route or url, clean(f.get("source") or ""), clean(f.get("sink") or ""),
                clean(f.get("probeType") or ""), sink_value,
            ),
        })
    return items


def msg_route_scope_key(raw):
    raw = str(raw or "").strip()
    if not raw:
        return ""
    try:
        parts = urlsplit(raw)
        if parts.scheme and parts.netloc:
            out = f"{parts.scheme}://{parts.netloc}{parts.path or '/'}"
            if parts.fragment:
                out += "#" + parts.fragment
            return out
    except Exception:
        pass
    return raw


def msg_listener_form(listener):
    form = str(listener.get("form") or "").strip()
    if form:
        return form
    if listener.get("property"):
        return "onmessage property"
    if listener.get("object"):
        return "handleEvent object"
    return "addEventListener"


def msg_listener_key(listener):
    sig = str(listener.get("sig") or "").strip()
    if sig:
        return sig
    guard = listener.get("guard") if isinstance(listener.get("guard"), dict) else {}
    return "|".join((
        str(listener.get("event") or ""),
        str(listener.get("target") or ""),
        str(guard.get("strength") or ""),
        str(guard.get("evidence") or ""),
        msg_listener_form(listener),
    ))


def code_fence(text):
    longest = 0
    for m in re.finditer(r"`+", str(text or "")):
        longest = max(longest, len(m.group(0)))
    return "`" * max(3, longest + 1)


def msg_listener_identity(listener):
    guard = listener.get("guard") if isinstance(listener.get("guard"), dict) else {}
    handler = str(guard.get("handler") or "").strip()
    if handler:
        return "handler:" + handler
    return "metadata:" + msg_listener_key(listener)


def build_msg_route_results_md(msg_results, generated_at):
    routes = []
    by_key = {}
    for result in msg_results or []:
        if not isinstance(result, dict):
            continue
        route_raw = str(result.get("loadedUrl") or result.get("url") or "").strip()
        if not route_raw:
            continue
        key = msg_route_scope_key(route_raw) or route_raw
        entry = by_key.get(key)
        if entry is None:
            entry = {
                "route": key,
                "listeners": {},
                "legacy_count": 0,
                "has_details": False,
            }
            by_key[key] = entry
            routes.append(entry)
        details = result.get("listenerDetails")
        if isinstance(details, list):
            entry["has_details"] = True
            for listener in details:
                if not isinstance(listener, dict):
                    continue
                route = listener.get("route")
                if route and msg_route_scope_key(route) != key:
                    continue
                lk = msg_listener_key(listener)
                if lk and lk not in entry["listeners"]:
                    entry["listeners"][lk] = listener
        else:
            try:
                entry["legacy_count"] = max(
                    entry["legacy_count"], int(result.get("listeners") or 0)
                )
            except (TypeError, ValueError):
                pass

    unique_by_identity = {}
    unique_listeners = []
    for idx, entry in enumerate(routes, 1):
        entry["idx"] = idx
        entry["total"] = len(entry["listeners"]) if entry["has_details"] else entry["legacy_count"]
        entry["new_listeners"] = []
        entry["repeated_ids"] = []
        if not entry["has_details"]:
            continue
        for listener in entry["listeners"].values():
            ident = msg_listener_identity(listener)
            ul = unique_by_identity.get(ident)
            is_new = ul is None
            if is_new:
                ul = {
                    "id": "UL-" + str(len(unique_listeners) + 1).zfill(3),
                    "first_route_idx": idx,
                    "occurrences": 0,
                    "route_ids": [],
                    "route_seen": set(),
                    "targets": [],
                    "forms": [],
                    "guards": [],
                    "first_listener": listener,
                }
                unique_by_identity[ident] = ul
                unique_listeners.append(ul)
            ul["occurrences"] += 1
            if idx not in ul["route_seen"]:
                ul["route_seen"].add(idx)
                ul["route_ids"].append(idx)
            guard = listener.get("guard") if isinstance(listener.get("guard"), dict) else {}
            for field, values in (
                ("target", ul["targets"]),
                ("form", ul["forms"]),
                ("guard", ul["guards"]),
            ):
                if field == "form":
                    value = msg_listener_form(listener)
                elif field == "guard":
                    value = str(guard.get("strength") or "none")
                else:
                    value = str(listener.get("target") or "unknown")
                if value not in values:
                    values.append(value)
            if is_new:
                entry["new_listeners"].append(ul)
            else:
                entry["repeated_ids"].append(ul["id"])

    saved_routes = [e for e in routes if e["has_details"] and e["new_listeners"]]
    repeated_routes = [
        e for e in routes
        if e["has_details"] and e["total"] and not e["new_listeners"]
    ]
    legacy_routes = [
        e for e in routes
        if not e["has_details"] and e["total"]
    ]
    empty_routes = [e for e in routes if e["total"] == 0]
    total_occurrences = sum(ul["occurrences"] for ul in unique_listeners)

    lines = ["# msg hunter route event listener results", "", f"generated: {generated_at}", ""]
    if not routes:
        lines.extend(["no routes with message listener data.", ""])
        return "\n".join(lines) + "\n"

    lines.append(f"- route blocks: {len(routes)}")
    lines.append(f"- listener occurrences: {total_occurrences}")
    lines.append(f"- unique listeners: {len(unique_listeners)}")
    lines.append(f"- saved routes (first loaded new/unique listeners): {len(saved_routes)}")
    lines.append(f"- repeated-listener routes (not re-saved): {len(repeated_routes)}")
    lines.append(f"- routes with no message listeners: {len(empty_routes)}")
    if legacy_routes:
        lines.append(f"- routes with listener details not captured: {len(legacy_routes)}")
    lines.append("")
    lines.append(
        "Each unique listener handler source is saved in full only at the first route that loaded it. "
        "Repeated occurrences are recorded by listener ID instead of saving the same handler source again."
    )
    lines.append("")

    if saved_routes:
        lines.append("## saved routes (first loaded new/unique listeners)")
        lines.append("")
    for entry in saved_routes:
        lines.append(f"## route {entry['idx']}: {entry['route']}")
        lines.append("")
        lines.append(f"- total unique event listeners: {entry['total']}")
        lines.append(f"- new unique listeners saved: {len(entry['new_listeners'])}")
        lines.append(f"- repeated listeners not re-saved: {len(entry['repeated_ids'])}")
        if entry["repeated_ids"]:
            lines.append("- repeated listener IDs on this route: " + ", ".join(entry["repeated_ids"]))
        lines.append("")
        for lidx, ul in enumerate(entry["new_listeners"], 1):
            listener = ul["first_listener"]
            guard = listener.get("guard") if isinstance(listener.get("guard"), dict) else {}
            event = str(listener.get("event") or "")
            target = str(listener.get("target") or "")
            form = msg_listener_form(listener)
            strength = str(guard.get("strength") or "none")
            evidence = str(guard.get("evidence") or "")
            handler = str(guard.get("handler") or "").strip()
            lines.append(f"### listener {lidx}")
            lines.append("")
            lines.append(f"- unique listener: {ul['id']}")
            lines.append(f"- total occurrences: {ul['occurrences']}")
            lines.append(f"- unique routes: {len(ul['route_ids'])}")
            lines.append(f"- other unique routes loading this listener: {max(0, len(ul['route_ids']) - 1)}")
            lines.append(f"- event: {event}")
            lines.append(f"- target: {target}")
            lines.append(f"- form: {form}")
            lines.append(f"- guard: {strength}")
            if evidence:
                lines.append(f"- guard evidence: {evidence}")
            lines.append("- handler source:")
            lines.append("")
            if handler:
                fence = code_fence(handler)
                lines.append(fence + "js")
                lines.append(handler)
                lines.append(fence)
            else:
                lines.append("(handler source not captured)")
            lines.append("")

    repeated_rows = sorted(repeated_routes + legacy_routes, key=lambda e: e["idx"])
    if repeated_rows:
        lines.append("## repeated listener occurrences (not re-saved)")
        lines.append("")
        lines.append("| Route | URL | Repeated listener IDs / note |")
        lines.append("|---:|---|---|")
        for entry in repeated_rows:
            if entry["has_details"]:
                detail = ", ".join(entry["repeated_ids"]) or "-"
            else:
                detail = f"listener details not captured ({entry['total']} listener(s))"
            lines.append(
                f"| {entry['idx']} | {cell(entry['route'], 300)} | {detail} |"
            )
        lines.append("")
    return "\n".join(lines) + "\n"


def scanner_error_text(result):
    if not isinstance(result, dict):
        return "invalid result"
    for key in ("error", "note"):
        v = result.get(key)
        if v:
            return clean(v)
    notes = result.get("notes")
    if isinstance(notes, list) and notes:
        return clean("; ".join(str(x) for x in notes))
    return clean(result.get("status") or "scan error")


def result_is_budget_interrupted(result):
    if not isinstance(result, dict):
        return False
    if result.get("deadline") is True:
        return True
    text = (str(result.get("error") or "") + " " + str(result.get("note") or "")).lower()
    return "budget" in text or "deadline" in text


def build_results_md(ctx):
    lines = []
    add = lines.append

    add("# Scan Results")
    add("")
    if ctx["run_url"]:
        add(f"- **Workflow run:** [#{ctx['run_number'] or ctx['run_id']}]({ctx['run_url']}) (run id `{ctx['run_id']}`)")
    else:
        add(f"- **Workflow run id:** `{ctx['run_id'] or 'local'}`")
    add(f"- **Trigger mode:** {'Continuation (resume=true)' if ctx['resumed'] else 'Fresh scan'}")
    add(f"- **Workflow status:** {ctx['status_text']}")
    add(f"- **Scan started:** {ctx['started_at']}")
    add(f"- **Scan completed:** {ctx['completed_at']}")
    add(f"- **Elapsed:** {ctx['elapsed']}")
    add("")
    add("## Summary")
    add("")
    add("| Metric | Count |")
    add("|---|---:|")
    add(f"| Total URLs submitted for scanning | {ctx['total_submitted']} |")
    add(f"| URLs successfully tested (both scanners) | {ctx['tested_ok']} |")
    add(f"| URLs remaining untested | {ctx['remaining_count']} |")
    add(f"| URLs permanently failed after {ctx['max_error_attempts']} attempts | {len(ctx['terminal_failed'])} |")
    add(f"| Confirmed findings | {ctx['confirmed_total']} |")
    add(f"| Failed / errored URLs | {ctx['failed_count']} |")
    add(f"| Invalid input lines | {ctx['invalid_count']} |")
    add(f"| Continuation scheduled | {'Yes' if ctx['continuation'] else 'No'} |")
    add("")
    add(
        "A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it "
        "without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted "
        "as confirmed findings."
    )
    add("")

    add("## DOM Hunter Results")
    add("")
    d = ctx["dom"]
    add(f"- **URLs with a result this run:** {d['result_count']}")
    add(f"- **Status breakdown this run:** CONFIRMED {d['confirmed_count']}, FLOW_ONLY {d['flow_only_count']}, NO_FINDING {d['no_finding_count']}, ERROR {d['error_count']}")
    add(f"- **Submitted URLs with successful DOM Hunter coverage:** {d['covered_submitted']}/{ctx['total_submitted']}")
    add(f"- **Confirmed findings this run:** {len(ctx['dom_confirmed'])}")
    if d["flow_only_urls"]:
        add(f"- **Unconfirmed flow-only URLs (not confirmed vulnerabilities):** {len(d['flow_only_urls'])}")
        for u in d["flow_only_urls"][:MAX_LISTED]:
            add(f"  - {code(u, 400)}")
        if len(d["flow_only_urls"]) > MAX_LISTED:
            add(f"  - … and {len(d['flow_only_urls']) - MAX_LISTED} more")
    if d["errors"]:
        add(f"- **Errors this run:** {len(d['errors'])}")
        for e in d["errors"][:MAX_LISTED]:
            add(f"  - {code(e['url'], 300)} — {clean(e['error'])[:300]}")
        if len(d["errors"]) > MAX_LISTED:
            add(f"  - … and {len(d['errors']) - MAX_LISTED} more")
    if d["meta"].get("error"):
        add(f"- **Scanner startup/runtime error:** {clean(d['meta'].get('error'))[:300]}")
    add("")

    add("## MSG Hunter Results")
    add("")
    m = ctx["msg"]
    add(f"- **URLs with a result this run:** {m['result_count']}")
    add(f"- **Status breakdown this run:** CONFIRMED {m['confirmed_count']}, SIGNAL_ONLY {m['signal_only_count']}, NO_FINDING {m['no_finding_count']}, ERROR {m['error_count']}")
    add(f"- **Submitted URLs with successful MSG Hunter coverage:** {m['covered_submitted']}/{ctx['total_submitted']}")
    add(f"- **Confirmed findings this run:** {len(ctx['msg_confirmed'])}")
    if m["signal_only_urls"]:
        add(f"- **Unconfirmed signal-only URLs (not confirmed vulnerabilities):** {len(m['signal_only_urls'])}")
        for u in m["signal_only_urls"][:MAX_LISTED]:
            add(f"  - {code(u, 400)}")
        if len(m["signal_only_urls"]) > MAX_LISTED:
            add(f"  - … and {len(m['signal_only_urls']) - MAX_LISTED} more")
    if m["errors"]:
        add(f"- **Errors this run:** {len(m['errors'])}")
        for e in m["errors"][:MAX_LISTED]:
            add(f"  - {code(e['url'], 300)} — {clean(e['error'])[:300]}")
        if len(m["errors"]) > MAX_LISTED:
            add(f"  - … and {len(m['errors']) - MAX_LISTED} more")
    if m["meta"].get("error"):
        add(f"- **Scanner startup/runtime error:** {clean(m['meta'].get('error'))[:300]}")
    add("")

    add("## Confirmed Findings")
    add("")
    if ctx["confirmed_total"]:
        add(f"{ctx['confirmed_total']} confirmed finding(s) recorded in `confirmed-findings.md` (DOM Hunter: {len(ctx['dom_confirmed'])}, MSG Hunter: {len(ctx['msg_confirmed'])}).")
    else:
        add("No confirmed findings in this run. See `confirmed-findings.md`.")
    add("")

    add("## Failed / Errored URLs")
    add("")
    if ctx["failures"]:
        add("| URL | Scanner | Attempts | Error |")
        add("|---|---|---:|---|")
        for f in ctx["failures"][:MAX_LISTED]:
            attempts = f.get("attempts")
            attempts_text = str(attempts) if attempts is not None else "-"
            if f.get("terminal"):
                attempts_text += " (terminal)"
            add(f"| {cell(f['url'], 350)} | {cell(f['scanner'])} | {attempts_text} | {cell(f['error'], 300)} |")
        if len(ctx["failures"]) > MAX_LISTED:
            add("")
            add(f"… and {len(ctx['failures']) - MAX_LISTED} more.")
    else:
        add("None.")
    add("")
    if ctx["invalid"]:
        add("### Invalid input lines")
        add("")
        for line in ctx["invalid"][:MAX_LISTED]:
            add(f"- {code(line, 350)}")
        if len(ctx["invalid"]) > MAX_LISTED:
            add(f"- … and {len(ctx['invalid']) - MAX_LISTED} more")
        add("")

    add("## Time-Budget Interrupted URLs")
    add("")
    if ctx["budget_interrupted"]:
        add(f"{len(ctx['budget_interrupted'])} scanner/URL attempt(s) stopped by the time budget; those URLs remain untested:")
        add("")
        for item in ctx["budget_interrupted"][:MAX_LISTED]:
            add(f"- {item}")
        if len(ctx["budget_interrupted"]) > MAX_LISTED:
            add(f"- … and {len(ctx['budget_interrupted']) - MAX_LISTED} more")
    elif ctx["not_reached_counts"]["dom"] or ctx["not_reached_counts"]["msg"]:
        add(
            f"Not reached before the budget stop: DOM Hunter {ctx['not_reached_counts']['dom']}, "
            f"MSG Hunter {ctx['not_reached_counts']['msg']} URL(s). These URLs remain untested."
        )
    else:
        add("None.")
    add("")

    add("## Remaining Untested URLs")
    add("")
    if ctx["remaining"]:
        add(f"{len(ctx['remaining'])} URL(s) remain untested (see `hunter/state/remaining-urls.txt`):")
        add("")
        for u in ctx["remaining"][:MAX_LISTED]:
            terminal = " — permanently failed" if u in ctx["terminal_failed_set"] else ""
            add(f"- {code(u, 400)}{terminal}")
        if len(ctx["remaining"]) > MAX_LISTED:
            add(f"- … and {len(ctx['remaining']) - MAX_LISTED} more")
    else:
        add("None — all submitted URLs were successfully tested.")
    add("")

    add("## Continuation")
    add("")
    if ctx["continuation"]:
        add(
            f"The {ctx['budget']}s time budget was reached with {ctx['remaining_count']} untested URL(s) remaining. "
            "The next scan window will resume from the remaining untested URLs."
        )
    elif ctx["terminal_failed"] and not ctx["retryable_failed"] and not ctx["scanner_crashed"]:
        add(
            f"All {len(ctx['terminal_failed'])} remaining URL(s) failed after {ctx['max_error_attempts']} attempts "
            "and are treated as permanently failed. The pipeline will continue with the next stage/domain; "
            "no manual intervention is required."
        )
    elif ctx["retryable_failed"] and not ctx["scanner_crashed"]:
        add(
            f"{len(ctx['retryable_failed'])} URL(s) have retryable errors and will be retried in the current "
            "or next scan window."
        )
    elif ctx["remaining_count"]:
        add(
            "The time budget was not reached, so no automatic continuation was scheduled. "
            "See errors above and re-run manually after fixing the issue."
        )
    else:
        add("No continuation needed; all submitted URLs are complete.")
    add("")
    return "\n".join(lines)


def build_confirmed_md(ctx):
    lines = []
    add = lines.append

    add("# Confirmed Findings")
    add("")
    if ctx["run_url"]:
        add(f"- **Workflow run:** [#{ctx['run_number'] or ctx['run_id']}]({ctx['run_url']})")
    add(f"- **Scan started:** {ctx['started_at']}")
    add(f"- **Scan completed:** {ctx['completed_at']}")
    add(f"- **Confirmed findings in this run:** {ctx['confirmed_total']} (DOM Hunter: {len(ctx['dom_confirmed'])}, MSG Hunter: {len(ctx['msg_confirmed'])})")
    add("")
    add(
        "> Only findings confirmed by the scanners' runtime verification checks are listed here. "
        "Unconfirmed flows, signal-only observations, and scanner errors are excluded and kept in `results.md`."
    )
    add("")

    for scanner_name, items in (("DOM Hunter", ctx["dom_confirmed"]), ("MSG Hunter", ctx["msg_confirmed"])):
        add(f"## {scanner_name}")
        add("")
        if not items:
            add(f"No confirmed {scanner_name} findings in this run.")
            add("")
            continue
        for idx, item in enumerate(items, 1):
            add(f"### {idx}. [{clean(item['type'])}] {clean(item['url'])}")
            add("")
            add(f"- **Affected URL:** {clean(item['url'])}")
            add(f"- **Vulnerability type:** {clean(item['type'])}")
            add(f"- **Scanner:** {item['scanner']}")
            add(f"- **Confirmation status:** {clean(item['confirmation'])}")
            if item.get("source"):
                add(f"- **Source:** {code(item['source'], 300)}")
            if item.get("sink"):
                add(f"- **Sink:** {code(item['sink'], 300)}")
            add(f"- **Relevant evidence:** {clean(item['evidence'])[:1500]}")
            add("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Finalize a per-domain Hunter run.")
    parser.add_argument("--domain-dir", required=True, help="Per-domain data directory")
    args = parser.parse_args()

    global HUNTER_DIR, STATE_DIR, RUN_DIR
    domain_dir = Path(args.domain_dir).resolve()
    HUNTER_DIR = domain_dir / "hunter"
    STATE_DIR = HUNTER_DIR / "state"
    RUN_DIR = HUNTER_DIR / "run"
    STATE_DIR.mkdir(parents=True, exist_ok=True)

    run_info = read_json(RUN_DIR / "run-info.json", {}) or {}
    submitted = read_lines(RUN_DIR / "submitted-urls.txt")
    submitted_set = set(submitted)
    invalid = read_lines(RUN_DIR / "invalid-urls.txt")

    dom_meta = read_json(RUN_DIR / "dom-hunter.meta.json", {}) or {}
    msg_meta = read_json(RUN_DIR / "msg-hunter.meta.json", {}) or {}
    dom_json = read_json(RUN_DIR / "dom-hunter.json", {"results": []}) or {}
    msg_json = read_json(RUN_DIR / "msg-hunter.json", {"results": []}) or {}

    dom_results = dom_json.get("results") if isinstance(dom_json, dict) else []
    if not isinstance(dom_results, list):
        dom_results = []
    msg_results = msg_json.get("results") if isinstance(msg_json, dict) else []
    if not isinstance(msg_results, list):
        msg_results = []

    dom_before_lines = read_lines(STATE_DIR / "dom-tested.txt")
    msg_before_lines = read_lines(STATE_DIR / "msg-tested.txt")
    dom_before = set(dom_before_lines)
    msg_before = set(msg_before_lines)
    dom_tested = set(dom_before)
    msg_tested = set(msg_before)

    dom_by_url = {}
    for r in dom_results:
        if isinstance(r, dict) and r.get("url"):
            dom_by_url[str(r["url"]).strip()] = r
    msg_by_url = {}
    for r in msg_results:
        if isinstance(r, dict) and r.get("url"):
            msg_by_url[str(r["url"]).strip()] = r

    for url, r in dom_by_url.items():
        if url in submitted_set and str(r.get("status") or "").upper() in DOM_OK:
            dom_tested.add(url)
    for url, r in msg_by_url.items():
        if url in submitted_set and str(r.get("status") or "").upper() in MSG_OK:
            msg_tested.add(url)

    fully_tested = dom_tested & msg_tested
    remaining = [u for u in submitted if u not in fully_tested]
    remaining_set = set(remaining)
    tested_ok = len(submitted) - len(remaining)

    # Persist tested lists for continuation skip logic.
    dom_tested_order = merge_ordered(dom_before_lines, dom_tested, submitted)
    msg_tested_order = merge_ordered(msg_before_lines, msg_tested, submitted)
    write_atomic(STATE_DIR / "dom-tested.txt", "\n".join(dom_tested_order) + ("\n" if dom_tested_order else ""))
    write_atomic(STATE_DIR / "msg-tested.txt", "\n".join(msg_tested_order) + ("\n" if msg_tested_order else ""))

    # Keep the immutable route list intact and persist remaining URLs separately.
    write_atomic(STATE_DIR / "remaining-urls.txt", "\n".join(remaining) + ("\n" if remaining else ""))

    def analyze_dom():
        errs = []
        flow_only = []
        counts = {"CONFIRMED": 0, "FLOW_ONLY": 0, "NO_FINDING": 0, "ERROR": 0}
        result_count = 0
        budget_interrupted = []
        for url in submitted:
            r = dom_by_url.get(url)
            if not r:
                continue
            result_count += 1
            status = str(r.get("status") or "").upper()
            # Derive confirmed status from qualified findings too, so a
            # runtime-verified CSPT inside a result is not lost if an older
            # runner labeled the URL flow-only.
            if status == "FLOW_ONLY" and extract_dom_confirmed(url, r):
                status = "CONFIRMED"
            if status in counts:
                counts[status] += 1
            if status == "FLOW_ONLY":
                flow_only.append(url)
            elif status == "ERROR":
                if result_is_budget_interrupted(r):
                    budget_interrupted.append(("dom", url, scanner_error_text(r)))
                else:
                    errs.append({"url": url, "scanner": "DOM Hunter", "error": scanner_error_text(r)})
        return {
            "result_count": result_count,
            "confirmed_count": counts["CONFIRMED"],
            "flow_only_count": counts["FLOW_ONLY"],
            "no_finding_count": counts["NO_FINDING"],
            "error_count": counts["ERROR"],
            "flow_only_urls": flow_only,
            "errors": errs,
            "budget_interrupted": budget_interrupted,
            "covered_submitted": sum(1 for u in submitted if u in dom_tested),
            "meta": dom_meta,
        }

    def analyze_msg():
        errs = []
        signal_only = []
        counts = {"CONFIRMED": 0, "SIGNAL_ONLY": 0, "NO_FINDING": 0, "ERROR": 0}
        result_count = 0
        budget_interrupted = []
        for url in submitted:
            r = msg_by_url.get(url)
            if not r:
                continue
            result_count += 1
            status = str(r.get("status") or "").upper()
            if status in counts:
                counts[status] += 1
            if status == "SIGNAL_ONLY":
                signal_only.append(url)
            elif status == "ERROR":
                if result_is_budget_interrupted(r):
                    budget_interrupted.append(("msg", url, scanner_error_text(r)))
                else:
                    errs.append({"url": url, "scanner": "MSG Hunter", "error": scanner_error_text(r)})
        return {
            "result_count": result_count,
            "confirmed_count": counts["CONFIRMED"],
            "signal_only_count": counts["SIGNAL_ONLY"],
            "no_finding_count": counts["NO_FINDING"],
            "error_count": counts["ERROR"],
            "signal_only_urls": signal_only,
            "errors": errs,
            "budget_interrupted": budget_interrupted,
            "covered_submitted": sum(1 for u in submitted if u in msg_tested),
            "meta": msg_meta,
        }

    dom_info = analyze_dom()
    msg_info = analyze_msg()

    now = time.time()
    completed_at = iso_utc(now)
    deadline_epoch = float(run_info.get("deadlineEpoch") or os.environ.get("RUN_DEADLINE_EPOCH") or 0)
    started_at = run_info.get("startedAt") or os.environ.get("RUN_STARTED_AT") or completed_at
    started_dt = parse_time(started_at)
    completed_dt = parse_time(completed_at)

    dom_deadline_flag = bool(dom_meta.get("deadlineReached")) or bool(dom_json.get("deadlineReached") if isinstance(dom_json, dict) else False)
    msg_deadline_flag = bool(msg_meta.get("deadlineReached")) or bool(msg_json.get("deadlineReached") if isinstance(msg_json, dict) else False)
    any_result_deadline = any(result_is_budget_interrupted(r) for r in list(dom_results) + list(msg_results))
    time_expired = deadline_epoch > 0 and now >= deadline_epoch - 15
    budget_reached = bool(time_expired or dom_deadline_flag or msg_deadline_flag or any_result_deadline)

    failures = []
    failures.extend(dom_info["errors"])
    failures.extend(msg_info["errors"])

    # Missing results handling.
    not_reached = {"dom": 0, "msg": 0}
    not_reached_urls = set()
    for url in submitted:
        if url not in dom_by_url and url not in dom_before and url not in dom_tested:
            if budget_reached:
                not_reached["dom"] += 1
                not_reached_urls.add(url)
            else:
                failures.append({"url": url, "scanner": "DOM Hunter", "error": "no result produced (scanner stopped or crashed)"})
        if url not in msg_by_url and url not in msg_before and url not in msg_tested:
            if budget_reached:
                not_reached["msg"] += 1
                not_reached_urls.add(url)
            else:
                failures.append({"url": url, "scanner": "MSG Hunter", "error": "no result produced (scanner stopped or crashed)"})

    # Scanner-level failures reported by wrapper scripts.
    scanner_crashed = False
    for name, meta in (("DOM Hunter", dom_meta), ("MSG Hunter", msg_meta)):
        if meta.get("error"):
            failures.append({"url": "(scanner)", "scanner": name, "error": clean(meta.get("error"))})
            scanner_crashed = True
        exit_code = meta.get("exitCode")
        if isinstance(exit_code, int) and exit_code != 0:
            if not meta.get("deadlineReached") and not budget_reached:
                failures.append({"url": "(scanner)", "scanner": name, "error": f"scanner exited with code {exit_code}"})
                scanner_crashed = True

    for line in invalid:
        failures.append({"url": "(input)", "scanner": "Input validation", "error": f"invalid URL line ignored — {clean(line)}"})

    # Track per-URL failure attempts across scan runs. Persistent per-URL
    # errors (for example HTTP 400 or TLS certificate failures) must not keep
    # the whole pipeline stuck forever; after MAX_ERROR_ATTEMPTS they become
    # terminal and the scanner advances to the next stage/domain.
    failed_attempts_path = STATE_DIR / "failed-attempts.json"
    failed_attempts_raw = read_json(failed_attempts_path, {})
    failed_attempts = {}
    if isinstance(failed_attempts_raw, dict):
        for key, value in failed_attempts_raw.items():
            if not isinstance(key, str):
                continue
            if isinstance(value, dict):
                try:
                    attempts_count = int(value.get("attempts", 0) or 0)
                except (TypeError, ValueError):
                    attempts_count = 0
                entry = dict(value)
                entry["attempts"] = attempts_count
            else:
                try:
                    entry = {"attempts": int(value or 0)}
                except (TypeError, ValueError):
                    entry = {"attempts": 0}
            failed_attempts[key] = entry

    failure_by_url = {}
    for failure in failures:
        url = failure.get("url")
        if url in remaining_set and failure.get("scanner") in ("DOM Hunter", "MSG Hunter"):
            failure_by_url.setdefault(url, []).append(failure)

    budget_urls = set(not_reached_urls)
    for kind, url, _err in dom_info["budget_interrupted"] + msg_info["budget_interrupted"]:
        budget_urls.add(url)

    if not scanner_crashed:
        for url in list(failed_attempts):
            if url not in remaining_set:
                del failed_attempts[url]
        for url in remaining:
            if url in budget_urls:
                continue
            entries = failure_by_url.get(url)
            if not entries:
                failures.append({
                    "url": url,
                    "scanner": "Hunter",
                    "error": "no terminal result after scan finished",
                })
                entries = [failures[-1]]
            entry = failed_attempts.get(url)
            if not isinstance(entry, dict):
                entry = {"attempts": 0}
            entry["attempts"] = int(entry.get("attempts", 0) or 0) + 1
            entry["lastError"] = clean("; ".join(str(e.get("error") or "") for e in entries))[:500]
            entry["updatedAt"] = completed_at
            failed_attempts[url] = entry
        write_json(failed_attempts_path, failed_attempts)

    terminal_failed = []
    retryable_failed = []
    for url in remaining:
        if not scanner_crashed and url not in budget_urls:
            attempts_count = int((failed_attempts.get(url) or {}).get("attempts", 0) or 0)
            if attempts_count >= MAX_ERROR_ATTEMPTS:
                terminal_failed.append(url)
            else:
                retryable_failed.append(url)
        else:
            retryable_failed.append(url)
    terminal_failed_set = set(terminal_failed)

    for failure in failures:
        url = failure.get("url")
        entry = failed_attempts.get(url) if isinstance(failed_attempts.get(url), dict) else None
        if entry:
            failure["attempts"] = int(entry.get("attempts", 0) or 0)
            failure["terminal"] = url in terminal_failed_set

    dom_confirmed = []
    seen_keys = set()
    dom_confirmed_seen_route = 0
    for url in submitted:
        r = dom_by_url.get(url)
        if not r:
            continue
        for item in extract_dom_confirmed(url, r):
            if item["key"] in seen_keys:
                continue
            seen_keys.add(item["key"])
            dom_confirmed.append(item)

    msg_confirmed = []
    for url in submitted:
        r = msg_by_url.get(url)
        if not r:
            continue
        for item in extract_msg_confirmed(url, r):
            if item["key"] in seen_keys:
                continue
            seen_keys.add(item["key"])
            msg_confirmed.append(item)

    confirmed_total = len(dom_confirmed) + len(msg_confirmed)

    remaining_count = len(remaining)
    continuation = bool(remaining_count > 0 and budget_reached)

    # Build readable budget-interrupted summary.
    budget_interrupted = []
    for kind, url, err in dom_info["budget_interrupted"] + msg_info["budget_interrupted"]:
        scanner = "DOM Hunter" if kind == "dom" else "MSG Hunter"
        budget_interrupted.append(f"{scanner}: {code(url, 350)} — {clean(err)[:240]}")
    for scanner, key in (("DOM Hunter", "dom"), ("MSG Hunter", "msg")):
        if not_reached[key]:
            budget_interrupted.append(
                f"{scanner}: {not_reached[key]} submitted URL(s) not reached before the time budget stop"
            )

    if continuation:
        status_text = (
            f"Partial — time budget reached; {remaining_count} URL(s) remaining and queued for automatic continuation"
        )
    elif not submitted:
        status_text = "No URLs to scan" + (" (with input errors)" if failures else "")
    elif remaining_count == 0 and not failures and not scanner_crashed:
        status_text = "Completed — all submitted URLs were successfully tested"
    elif remaining_count == 0:
        status_text = "Completed with errors — all submitted URLs were processed, but some errors occurred"
    elif scanner_crashed:
        status_text = (
            f"Stopped with scanner error — {remaining_count} URL(s) remain untested; no automatic continuation scheduled"
        )
    elif terminal_failed and not retryable_failed:
        status_text = (
            f"Completed with URL errors — {len(terminal_failed)} URL(s) permanently failed after "
            f"{MAX_ERROR_ATTEMPTS} attempts; continuing pipeline"
        )
    elif retryable_failed:
        status_text = (
            f"Retrying — {len(retryable_failed)} URL(s) have retryable errors"
        )
    else:
        status_text = (
            f"Stopped with errors — {remaining_count} URL(s) remain untested; no automatic continuation scheduled"
        )

    server = os.environ.get("GITHUB_SERVER_URL", "")
    repo = os.environ.get("GITHUB_REPOSITORY", run_info.get("repository") or "")
    run_id = os.environ.get("GITHUB_RUN_ID", run_info.get("runId") or "")
    run_number = os.environ.get("GITHUB_RUN_NUMBER", run_info.get("runNumber") or "")
    run_url = f"{server}/{repo}/actions/runs/{run_id}" if server and repo and run_id else ""

    ctx = {
        "run_url": run_url,
        "run_id": run_id,
        "run_number": run_number,
        "resumed": bool(run_info.get("resume")) or os.environ.get("RUN_RESUME") == "true",
        "budget": run_info.get("budgetSeconds") or os.environ.get("RUN_BUDGET_SECONDS") or 21300,
        "status_text": status_text,
        "started_at": started_at,
        "completed_at": completed_at,
        "elapsed": format_duration(started_dt, completed_dt),
        "total_submitted": len(submitted),
        "tested_ok": tested_ok,
        "remaining_count": remaining_count,
        "remaining": remaining,
        "confirmed_total": confirmed_total,
        "dom_confirmed": dom_confirmed,
        "msg_confirmed": msg_confirmed,
        "failed_count": len(failures),
        "failures": failures,
        "invalid": invalid,
        "invalid_count": len(invalid),
        "dom": dom_info,
        "msg": msg_info,
        "continuation": continuation,
        "budget_interrupted": budget_interrupted,
        "not_reached_counts": not_reached,
        "max_error_attempts": MAX_ERROR_ATTEMPTS,
        "terminal_failed": terminal_failed,
        "terminal_failed_set": terminal_failed_set,
        "retryable_failed": retryable_failed,
        "scanner_crashed": scanner_crashed,
    }

    results_md = build_results_md(ctx)
    confirmed_md = build_confirmed_md(ctx)
    write_atomic(HUNTER_DIR / "results.md", results_md + "\n")
    write_atomic(HUNTER_DIR / "confirmed-findings.md", confirmed_md + "\n")
    route_results = RUN_DIR / "dom-hunter-route-results.md"
    if route_results.exists():
        route_results_text = route_results.read_text(encoding="utf-8", errors="replace")
    else:
        route_results_text = (
            "# dom hunter route runtime parameter results\n\n"
            f"generated: {completed_at}\n\n"
            "no routes with runtime parameter scan data.\n"
        )
    write_atomic(HUNTER_DIR / "dom-hunter-route-results.md", route_results_text)
    msg_route_results_text = build_msg_route_results_md(msg_results, completed_at)
    write_atomic(RUN_DIR / "msg-hunter-route-results.md", msg_route_results_text)
    write_atomic(HUNTER_DIR / "msg-hunter-route-results.md", msg_route_results_text)

    progress = {
        "updatedAt": completed_at,
        "runId": run_id,
        "runNumber": run_number,
        "resume": ctx["resumed"],
        "budgetSeconds": ctx["budget"],
        "totalSubmittedThisRun": len(submitted),
        "successfullyTestedThisRun": tested_ok,
        "remainingUntested": remaining_count,
        "confirmedFindingsThisRun": confirmed_total,
        "domConfirmedThisRun": len(dom_confirmed),
        "msgConfirmedThisRun": len(msg_confirmed),
        "domTestedCumulative": len(dom_tested),
        "msgTestedCumulative": len(msg_tested),
        "deadlineReached": bool(budget_reached),
        "continuationScheduled": continuation,
        "failedOrErroredUrls": len(failures),
        "invalidInputLines": len(invalid),
        "maxErrorAttempts": MAX_ERROR_ATTEMPTS,
        "terminalFailedUrls": len(terminal_failed),
        "retryableFailedUrls": len(retryable_failed),
        "scannerCrashed": bool(scanner_crashed),
        "workflowStatus": status_text,
    }
    write_json(STATE_DIR / "progress.json", progress)

    restart_marker = STATE_DIR / ".restart"
    if continuation:
        write_atomic(restart_marker, f"resume=true\nremaining={remaining_count}\n")
    elif restart_marker.exists():
        restart_marker.unlink()

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        try:
            with open(summary, "a", encoding="utf-8") as fh:
                fh.write(
                    "### Scan summary\n\n"
                    f"- Submitted: **{len(submitted)}**\n"
                    f"- Successfully tested: **{tested_ok}**\n"
                    f"- Remaining untested: **{remaining_count}**\n"
                    f"- Confirmed findings: **{confirmed_total}**\n"
                    f"- Failed/errored URLs: **{len(failures)}**\n"
                    f"- Status: {status_text}\n"
                    f"- Continuation scheduled: **{'yes' if continuation else 'no'}**\n\n"
                )
        except Exception as exc:
            print(f"Warning: could not write step summary: {exc}")

    print(
        f"Finalized: submitted={len(submitted)} tested={tested_ok} remaining={remaining_count} "
        f"confirmed={confirmed_total} failures={len(failures)} "
        f"terminal_failed={len(terminal_failed)} retryable_failed={len(retryable_failed)} "
        f"scanner_crashed={scanner_crashed} budget_reached={budget_reached} continuation={continuation}"
    )


if __name__ == "__main__":
    main()
