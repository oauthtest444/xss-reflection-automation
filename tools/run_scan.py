#!/usr/bin/env python3
"""Continuous per-domain recon pipeline with a resumable scan window.

For each pending domain in usefull-data/all-domains.txt:

    1. python3 extract_all_urls.py -d {domain} -o all-urls.txt
    2. python3 unique_routes.py -l all-urls.txt -o all-uniq-routs.txt \
           -p all-uniq-params.txt
    3. DOM Hunter + MSG Hunter (unauthenticated) on all-uniq-routs.txt
    4. python3 tools/xss_reflect_checker.py -l all-uniq-routs.txt \
           -p all-uniq-params.txt -o xss-vulnerable.txt

The script enforces a graceful time budget (default 5h55m), saves per-URL
progress for the Hunter and XSS stages, and removes a domain from
usefull-data/all-domains.txt only after every URL for that domain has been
scanned by both Hunters and the XSS checker.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

TIME_LIMIT_EXIT_CODE = 75
VALID_STAGES = ("extract", "unique", "hunter", "xss", "done")


# ============================================================
# HELPERS
# ============================================================

def utc_now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def write_atomic(path, text):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = str(path) + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    Path(tmp_path).replace(path)


def load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def save_json(path, data):
    write_atomic(path, json.dumps(data, indent=2) + "\n")


def read_domains(path):
    domains = []
    seen = set()
    if not Path(path).exists():
        return domains
    with open(path, "r", encoding="utf-8", errors="ignore") as handle:
        for line in handle:
            value = line.strip()
            if not value or value.startswith("#"):
                continue
            key = value.lower()
            if key not in seen:
                seen.add(key)
                domains.append(value)
    return domains


def remove_domain(path, domain):
    path = Path(path)
    if not path.exists():
        return False
    target = domain.strip().lower()
    changed = False
    kept = []
    with open(path, "r", encoding="utf-8", errors="ignore") as handle:
        for line in handle:
            stripped = line.strip()
            if stripped and not stripped.startswith("#") and stripped.lower() == target:
                changed = True
                continue
            kept.append(line.rstrip("\n"))
    if changed:
        write_atomic(path, "\n".join(kept) + ("\n" if kept else ""))
    return changed


def count_lines(path):
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as handle:
            return sum(1 for line in handle if line.strip())
    except OSError:
        return 0


def read_urls(path):
    urls = []
    seen = set()
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as handle:
            for line in handle:
                url = line.strip()
                if url and url not in seen:
                    seen.add(url)
                    urls.append(url)
    except OSError:
        pass
    return urls


def wait_for_processes(procs, hard_limit):
    """Wait for processes until completion or hard_limit; return (timed_out, rcs)."""
    timed_out = False
    while True:
        if all(proc.poll() is not None for proc in procs):
            break
        if time.time() >= hard_limit:
            timed_out = True
            for proc in procs:
                if proc.poll() is None:
                    proc.terminate()
            time.sleep(2)
            for proc in procs:
                if proc.poll() is None:
                    proc.kill()
            break
        time.sleep(0.5)
    rcs = []
    for proc in procs:
        try:
            rcs.append(proc.wait(timeout=10))
        except Exception:
            proc.kill()
            rcs.append(-1)
    return timed_out, rcs


def run_command(command, cwd, timeout):
    """Run a subprocess; return ('ok', rc), ('timeout', None), or ('error', msg)."""
    try:
        result = subprocess.run(
            command,
            cwd=str(cwd),
            timeout=max(1, int(timeout)),
        )
    except subprocess.TimeoutExpired:
        return "timeout", None
    except OSError as error:
        return "error", str(error)
    if result.returncode != 0:
        return "error", result.returncode
    return "ok", result.returncode


# ============================================================
# STATE
# ============================================================

def domain_state_path(domain_dir):
    return Path(domain_dir) / ".scan-state.json"


def load_domain_state(domain_dir, domain):
    data = load_json(domain_state_path(domain_dir)) or {}
    stage = data.get("stage")
    if stage not in VALID_STAGES:
        stage = "extract"
    return {"domain": domain, "stage": stage}


def save_domain_state(domain_dir, domain, stage):
    save_json(
        domain_state_path(domain_dir),
        {"domain": domain, "stage": stage, "updated_at": utc_now()},
    )


def save_global_state(state_file, domain, stage, domain_index=0):
    save_json(
        state_file,
        {
            "domain": domain,
            "stage": stage,
            "domain_index": int(domain_index),
            "updated_at": utc_now(),
        },
    )


# ============================================================
# REPORT GENERATION
# ============================================================

def domain_progress(domain_dir, domain):
    state = load_domain_state(domain_dir, domain)
    progress = load_json(Path(domain_dir) / "xss-progress.json") or {}
    vulnerable_file = Path(domain_dir) / "xss-vulnerable.txt"
    vulnerable = read_urls(vulnerable_file)
    progress_vulnerable = progress.get("vulnerable", [])
    if isinstance(progress_vulnerable, list):
        for url in progress_vulnerable:
            if isinstance(url, str) and url and url not in vulnerable:
                vulnerable.append(url)
    unique_routes_file = Path(domain_dir) / "all-uniq-routs.txt"
    return {
        "domain": domain,
        "stage": state["stage"],
        "all_urls": count_lines(Path(domain_dir) / "all-urls.txt"),
        "unique_routes": count_lines(unique_routes_file),
        "params": (
            count_lines(Path(domain_dir) / "all-uniq-params.txt")
            if unique_routes_file.exists()
            else 0
        ),
        "next_index": int(progress.get("next_index", 0) or 0),
        "total_urls": int(progress.get("total_urls", 0) or 0),
        "completed": bool(progress.get("completed", False)),
        "vulnerable": vulnerable,
    }


def iter_domain_dirs(data_dir):
    if not Path(data_dir).exists():
        return []
    return sorted(
        (path for path in Path(data_dir).iterdir() if path.is_dir()),
        key=lambda path: path.name.lower(),
    )


def collect_all_domain_progress(data_dir):
    results = []
    for domain_dir in iter_domain_dirs(data_dir):
        results.append(domain_progress(domain_dir, domain_dir.name))
    return results


def write_vuln_subs(data_dir, useful_dir):
    findings = []
    total_urls = 0
    for info in collect_all_domain_progress(data_dir):
        total_urls += len(info["vulnerable"])
        if not info["vulnerable"]:
            continue
        hosts = {}
        for url in info["vulnerable"]:
            try:
                host = (urlparse(url).hostname or "").lower()
            except ValueError:
                host = ""
            if not host:
                host = info["domain"]
            hosts.setdefault(host, []).append(url)
        findings.append((info["domain"], hosts))

    total_hosts = sum(len(hosts) for _, hosts in findings)

    lines = [
        "# Vulnerable Subdomains",
        "",
        f"Last updated: {utc_now()}",
        "",
        "Confirmed reflection findings from `xss_reflect_checker.py`.",
        "",
        f"- Domains with findings: {len(findings)}",
        f"- Subdomains/hosts with findings: {total_hosts}",
        f"- Reflected URLs: {total_urls}",
        "",
    ]

    if not findings:
        lines.append("_No confirmed reflections yet._")
        lines.append("")
    else:
        for domain, hosts in sorted(findings, key=lambda item: item[0].lower()):
            lines.append(f"## {domain}")
            lines.append("")
            for host in sorted(hosts, key=str.lower):
                urls = hosts[host]
                lines.append(f"- `{host}` — {len(urls)} reflected URL(s)")
                for url in urls:
                    lines.append(f"  - {url}")
            lines.append("")

    write_atomic(Path(useful_dir) / "vuln-subs.md", "\n".join(lines))


def write_summary(data_dir, useful_dir, domains_file, run_info, last_run_path):
    pending_domains = read_domains(domains_file)
    all_progress = collect_all_domain_progress(data_dir)
    completed = [info for info in all_progress if info["stage"] == "done"]
    with_findings = [info for info in all_progress if info["vulnerable"]]
    total_vulnerable_urls = sum(len(info["vulnerable"]) for info in all_progress)
    hosts = set()
    for info in with_findings:
        for url in info["vulnerable"]:
            try:
                host = (urlparse(url).hostname or "").lower()
            except ValueError:
                host = ""
            if host:
                hosts.add(host)

    current = None
    if pending_domains:
        current_domain = pending_domains[0]
        current_dir = Path(data_dir) / current_domain
        if current_dir.exists():
            current = domain_progress(current_dir, current_domain)
        else:
            current = {
                "domain": current_domain,
                "stage": "extract",
                "all_urls": 0,
                "unique_routes": 0,
                "params": 0,
                "next_index": 0,
                "total_urls": 0,
                "completed": False,
                "vulnerable": [],
            }

    start_epoch = run_info.get("start_epoch")
    end_epoch = time.time()
    started_at = run_info.get("started_at", "")
    ended_at = utc_now()
    duration = int(end_epoch - start_epoch) if start_epoch else 0
    reason = run_info.get("reason", "running")

    lines = [
        "# Scan Summary",
        "",
        f"Last updated: {ended_at}",
        "",
        "## Overall",
        "",
        f"- Pending domains: {len(pending_domains)}",
        f"- Completed domains: {len(completed)}",
        f"- Domains with confirmed reflections: {len(with_findings)}",
        f"- Subdomains/hosts with confirmed reflections: {len(hosts)}",
        f"- Reflected URLs: {total_vulnerable_urls}",
        "",
        "## Latest Run",
        "",
        f"- Started: {started_at}",
        f"- Finished: {ended_at}",
        f"- Duration: {duration // 3600}h {(duration % 3600) // 60}m {duration % 60}s",
        f"- Stop reason: `{reason}`",
        "",
    ]

    if current is None:
        lines.extend([
            "## Current Domain",
            "",
            "_No pending domains._",
            "",
        ])
    else:
        next_number = min(current["next_index"] + 1, current["total_urls"]) if current["total_urls"] else 0
        pct = (
            100.0 * current["next_index"] / current["total_urls"]
            if current["total_urls"]
            else 0.0
        )
        lines.extend([
            "## Current Domain",
            "",
            f"- Domain: `{current['domain']}`",
            f"- Stage: `{current['stage']}`",
            f"- Extracted URLs: {current['all_urls']}",
            f"- Unique routes: {current['unique_routes']}",
            f"- Unique parameters: {current['params']}",
            f"- XSS URL progress: {current['next_index']}/{current['total_urls']} "
            f"({pct:.1f}%)",
            f"- Next URL number: {next_number if current['total_urls'] else '—'}",
            f"- Domain reflected URLs: {len(current['vulnerable'])}",
            "",
        ])

    lines.extend([
        "## Pending Domains (first 10)",
        "",
    ])
    if pending_domains:
        for domain in pending_domains[:10]:
            lines.append(f"- `{domain}`")
        if len(pending_domains) > 10:
            lines.append(f"- ... and {len(pending_domains) - 10} more")
    else:
        lines.append("_All domains completed._")
    lines.append("")

    scored = [info for info in all_progress if info["total_urls"] or info["vulnerable"]]
    with_progress = sorted(
        [info for info in scored if info["total_urls"] > 0],
        key=lambda info: (info["next_index"] / info["total_urls"]),
        reverse=True,
    )
    if with_progress:
        lines.extend([
            "## Latest XSS Progress By Domain",
            "",
            "| Domain | Stage | URLs scanned/started | Total | Reflected |",
            "|---|---|---:|---:|---:|",
        ])
        for info in with_progress[:10]:
            lines.append(
                f"| `{info['domain']}` | `{info['stage']}` | "
                f"{info['next_index']} | {info['total_urls']} | "
                f"{len(info['vulnerable'])} |"
            )
        lines.append("")

    write_atomic(Path(useful_dir) / "summry.md", "\n".join(lines))
    save_json(last_run_path, run_info)


# ============================================================
# PIPELINE
# ============================================================

def process_domain(
    domain,
    root,
    data_dir,
    domains_file,
    state_file,
    work_deadline,
    min_stage_seconds,
    events,
):
    domain_dir = Path(data_dir) / domain
    domain_dir.mkdir(parents=True, exist_ok=True)
    state = load_domain_state(domain_dir, domain)

    while True:
        stage = state["stage"]
        if stage == "done":
            remove_domain(domains_file, domain)
            save_global_state(state_file, domain, "done", 0)
            return "done"

        remaining = work_deadline - time.time()
        if remaining <= min_stage_seconds:
            save_global_state(state_file, domain, stage, 0)
            save_domain_state(domain_dir, domain, stage)
            return "time"

        save_domain_state(domain_dir, domain, stage)
        save_global_state(state_file, domain, stage, 0)

        if stage == "extract":
            events.append(f"{utc_now()} [{domain}] extract: start")
            output = domain_dir / "all-urls.txt"
            rc = run_command(
                [
                    sys.executable,
                    str(Path(root) / "extract_all_urls.py"),
                    "-d",
                    domain,
                    "-o",
                    str(output),
                ],
                cwd=domain_dir,
                timeout=remaining,
            )[0]
            if rc == "timeout":
                events.append(f"{utc_now()} [{domain}] extract: time limit reached")
                return "time"
            if rc != "ok":
                events.append(f"{utc_now()} [{domain}] extract: failed")
                return "error"
            if not output.exists():
                write_atomic(output, "")
            events.append(
                f"{utc_now()} [{domain}] extract: done ({count_lines(output)} URLs)"
            )
            state = {"domain": domain, "stage": "unique"}
            continue

        if stage == "unique":
            urls_file = domain_dir / "all-urls.txt"
            if not urls_file.exists():
                events.append(
                    f"{utc_now()} [{domain}] unique: all-urls.txt missing, restarting extract"
                )
                state = {"domain": domain, "stage": "extract"}
                continue
            events.append(f"{utc_now()} [{domain}] unique: start")
            unique_file = domain_dir / "all-uniq-routs.txt"
            params_file = domain_dir / "all-uniq-params.txt"
            rc = run_command(
                [
                    sys.executable,
                    str(Path(root) / "unique_routes.py"),
                    "-l",
                    str(urls_file),
                    "-o",
                    str(unique_file),
                    "-p",
                    str(params_file),
                ],
                cwd=domain_dir,
                timeout=remaining,
            )[0]
            if rc == "timeout":
                events.append(f"{utc_now()} [{domain}] unique: time limit reached")
                return "time"
            if rc != "ok":
                events.append(f"{utc_now()} [{domain}] unique: failed")
                return "error"
            if not unique_file.exists():
                write_atomic(unique_file, "")
            if not params_file.exists():
                write_atomic(params_file, "")
            events.append(
                f"{utc_now()} [{domain}] unique: done "
                f"({count_lines(unique_file)} routes, {count_lines(params_file)} params)"
            )
            state = {"domain": domain, "stage": "hunter"}
            continue

        if stage == "hunter":
            routes_file = domain_dir / "all-uniq-routs.txt"
            if not routes_file.exists():
                events.append(
                    f"{utc_now()} [{domain}] hunter: input file missing, restarting unique"
                )
                state = {"domain": domain, "stage": "unique"}
                continue

            hunter_dir = domain_dir / "hunter"
            run_dir = hunter_dir / "run"
            log_dir = hunter_dir / "logs"
            state_dir = hunter_dir / "state"
            reports_dir = hunter_dir / "dom-reports"
            for directory in (hunter_dir, run_dir, log_dir, state_dir, reports_dir):
                directory.mkdir(parents=True, exist_ok=True)

            events.append(f"{utc_now()} [{domain}] hunter: start")
            prep_status, prep_detail = run_command(
                [
                    sys.executable,
                    str(Path(root) / "tools" / "prepare_run.py"),
                    "--domain-dir",
                    str(domain_dir),
                    "--input-file",
                    str(routes_file),
                    "--deadline-epoch",
                    str(int(work_deadline)),
                ],
                cwd=root,
                timeout=min(60, max(1, int(remaining))),
            )
            if prep_status != "ok":
                events.append(
                    f"{utc_now()} [{domain}] hunter: prepare failed ({prep_detail})"
                )
                return "error"

            env = os.environ.copy()
            stamp = f"{os.getpid()}-{int(time.time())}"
            safe_domain = "".join(
                ch if ch.isalnum() or ch in "-._" else "_" for ch in domain
            )
            env.update({
                "SCAN_RUN_DIR": str(run_dir),
                "SCAN_LOG_DIR": str(log_dir),
                "RUN_DEADLINE_EPOCH": str(int(work_deadline)),
                "SCAN_HEADERS_FILE": "/dev/null",
                "DH_AUTH_HEADERS_FILE": "/dev/null",
                "MH_AUTH_HEADERS_FILE": "/dev/null",
                "DH_BROWSER_PATH": env.get("DH_BROWSER_PATH", "/usr/bin/google-chrome-stable"),
                "MH_BROWSER_PATH": env.get("MH_BROWSER_PATH", "/usr/bin/google-chrome-stable"),
                "DH_PROFILE_DIR": f"/tmp/dom-hunter-profile-{safe_domain}-{stamp}",
                "MH_BROWSER_PROFILE": f"/tmp/msg-hunter-profile-{safe_domain}-{stamp}",
                "DH_REPORT_DIR": str(reports_dir),
                "MH_DB_PATH": str(run_dir / "msg-hunter.db"),
            })
            dom_env = env.copy()
            dom_env["SKIP_TESTED_FILE"] = str(state_dir / "dom-tested.txt")
            msg_env = env.copy()
            msg_env["SKIP_TESTED_FILE"] = str(state_dir / "msg-tested.txt")

            dom_log_path = log_dir / "dom-console.log"
            msg_log_path = log_dir / "msg-console.log"
            dom_log = open(dom_log_path, "w", encoding="utf-8")
            msg_log = open(msg_log_path, "w", encoding="utf-8")
            procs = []
            try:
                dom_proc = subprocess.Popen(
                    [
                        "bash",
                        str(Path(root) / "test-dom-hunter.sh"),
                        "-f",
                        str(routes_file),
                    ],
                    cwd=str(root),
                    env=dom_env,
                    stdout=dom_log,
                    stderr=subprocess.STDOUT,
                )
                procs.append(dom_proc)
                msg_proc = subprocess.Popen(
                    [
                        "bash",
                        str(Path(root) / "test-msg-hunter.sh"),
                        "-f",
                        str(routes_file),
                    ],
                    cwd=str(root),
                    env=msg_env,
                    stdout=msg_log,
                    stderr=subprocess.STDOUT,
                )
                procs.append(msg_proc)
                timed_out, codes = wait_for_processes(
                    procs, work_deadline + 45
                )
            except OSError as exc:
                for proc in procs:
                    if proc.poll() is None:
                        proc.terminate()
                time.sleep(1)
                for proc in procs:
                    if proc.poll() is None:
                        proc.kill()
                events.append(
                    f"{utc_now()} [{domain}] hunter: launch failed ({exc})"
                )
                return "error"
            finally:
                dom_log.close()
                msg_log.close()

            dom_rc, msg_rc = codes
            events.append(
                f"{utc_now()} [{domain}] hunter: scanners finished "
                f"(dom_rc={dom_rc}, msg_rc={msg_rc}, timed_out={timed_out})"
            )

            fin_status, fin_detail = run_command(
                [
                    sys.executable,
                    str(Path(root) / "tools" / "finalize.py"),
                    "--domain-dir",
                    str(domain_dir),
                ],
                cwd=root,
                timeout=120,
            )
            if fin_status != "ok":
                events.append(
                    f"{utc_now()} [{domain}] hunter: finalize failed ({fin_detail})"
                )
                return "error"

            hunter_progress = load_json(state_dir / "progress.json") or {}
            remaining_hunter = int(hunter_progress.get("remainingUntested", 0) or 0)
            deadline_reached = bool(hunter_progress.get("deadlineReached", False))
            failed_hunter = int(hunter_progress.get("failedOrErroredUrls", 0) or 0)
            terminal_failed = int(hunter_progress.get("terminalFailedUrls", 0) or 0)
            retryable_raw = hunter_progress.get("retryableFailedUrls")
            if retryable_raw is None:
                retryable_failed = max(0, remaining_hunter - terminal_failed)
            else:
                retryable_failed = int(retryable_raw or 0)
            scanner_crashed = bool(hunter_progress.get("scannerCrashed", False))
            events.append(
                f"{utc_now()} [{domain}] hunter: done "
                f"(remaining={remaining_hunter}, failed={failed_hunter}, "
                f"terminal_failed={terminal_failed}, retryable_failed={retryable_failed}, "
                f"scanner_crashed={scanner_crashed}, "
                f"confirmed={hunter_progress.get('confirmedFindingsThisRun', 0)}, "
                f"deadline={deadline_reached})"
            )

            if scanner_crashed:
                events.append(
                    f"{utc_now()} [{domain}] hunter: scanner crashed; stopping for this run"
                )
                return "error"
            if remaining_hunter == 0 or (
                retryable_failed == 0 and terminal_failed > 0
            ):
                if remaining_hunter > 0:
                    events.append(
                        f"{utc_now()} [{domain}] hunter: advancing past "
                        f"{terminal_failed} terminal failed URL(s)"
                    )
                state = {"domain": domain, "stage": "xss"}
                continue
            if (
                deadline_reached
                or timed_out
                or time.time() >= work_deadline - min_stage_seconds
            ):
                return "time"
            events.append(
                f"{utc_now()} [{domain}] hunter: retrying {retryable_failed} URL(s) "
                f"with unresolved errors"
            )
            continue

        if stage == "xss":
            routes_file = domain_dir / "all-uniq-routs.txt"
            params_file = domain_dir / "all-uniq-params.txt"
            if not routes_file.exists() or not params_file.exists():
                events.append(
                    f"{utc_now()} [{domain}] xss: input files missing, restarting unique"
                )
                state = {"domain": domain, "stage": "unique"}
                continue

            events.append(f"{utc_now()} [{domain}] xss: start")
            progress_file = domain_dir / "xss-progress.json"
            output_file = domain_dir / "xss-vulnerable.txt"
            cmd = [
                sys.executable,
                str(Path(root) / "tools" / "xss_reflect_checker.py"),
                "-l",
                str(routes_file),
                "-p",
                str(params_file),
                "-o",
                str(output_file),
                "--progress-file",
                str(progress_file),
                "--deadline",
                str(work_deadline),
            ]
            status, detail = run_command(cmd, cwd=domain_dir, timeout=remaining + 20)
            progress = load_json(progress_file) or {}

            if status == "timeout" or (
                status == "error" and detail == TIME_LIMIT_EXIT_CODE
            ):
                events.append(
                    f"{utc_now()} [{domain}] xss: time limit reached "
                    f"({progress.get('next_index', 0)}/"
                    f"{progress.get('total_urls', 0)} URLs started)"
                )
                return "time"
            if status == "error" and progress.get("completed") is True:
                status = "ok"
            if status == "error":
                events.append(f"{utc_now()} [{domain}] xss: failed")
                return "error"
            if status == "ok" and progress.get("completed") is True:
                events.append(
                    f"{utc_now()} [{domain}] xss: done "
                    f"({progress.get('total_urls', 0)}/"
                    f"{progress.get('total_urls', 0)} URLs, "
                    f"{len(read_urls(output_file))} reflected)"
                )
                state = {"domain": domain, "stage": "done"}
                save_domain_state(domain_dir, domain, "done")
                save_global_state(state_file, domain, "done", 0)
                remove_domain(domains_file, domain)
                return "done"

            events.append(
                f"{utc_now()} [{domain}] xss: time limit reached "
                f"({progress.get('next_index', 0)}/"
                f"{progress.get('total_urls', 0)} URLs started)"
            )
            return "time"

        events.append(f"{utc_now()} [{domain}] unknown stage: {stage}")
        return "error"


def main():
    parser = argparse.ArgumentParser(
        description="Run the resumable per-domain XSS reflection pipeline."
    )
    parser.add_argument(
        "--duration-minutes",
        type=float,
        default=355.0,
        help="Graceful scan window in minutes (default: 355 = 5h55m)",
    )
    parser.add_argument(
        "--deadline",
        type=float,
        default=None,
        help="Optional absolute Unix timestamp deadline (overrides duration)",
    )
    parser.add_argument(
        "--reserve-seconds",
        type=int,
        default=60,
        help="Stop work this many seconds before the external deadline (default: 60)",
    )
    parser.add_argument(
        "--min-stage-seconds",
        type=int,
        default=5,
        help="Minimum seconds required to start another stage (default: 5)",
    )
    parser.add_argument(
        "--data-dir",
        default=None,
        help="Data directory (default: <repo>/data)",
    )
    parser.add_argument(
        "--useful-dir",
        default=None,
        help="Useful-data directory (default: <repo>/usefull-data)",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    data_dir = Path(args.data_dir) if args.data_dir else root / "data"
    useful_dir = Path(args.useful_dir) if args.useful_dir else root / "usefull-data"
    domains_file = useful_dir / "all-domains.txt"
    state_file = data_dir / ".scan-state.json"
    last_run_path = data_dir / ".last-run.json"

    data_dir.mkdir(parents=True, exist_ok=True)
    useful_dir.mkdir(parents=True, exist_ok=True)

    # One-time migration from the legacy domain list location.
    legacy_domains = data_dir / "all-domains.txt"
    if not domains_file.exists() and legacy_domains.exists():
        shutil.copyfile(legacy_domains, domains_file)

    started = time.time()
    deadline = args.deadline if args.deadline is not None else started + args.duration_minutes * 60
    work_deadline = deadline - args.reserve_seconds

    run_info = {
        "started_at": utc_now(),
        "start_epoch": started,
        "deadline_epoch": deadline,
        "duration_minutes": args.duration_minutes,
        "events": [],
        "reason": "running",
    }

    events = run_info["events"]
    outcome = "done"

    while True:
        if not domains_file.exists():
            events.append(f"{utc_now()} all-domains.txt missing; creating empty list")
            write_atomic(domains_file, "")

        pending = read_domains(domains_file)
        if not pending:
            run_info["reason"] = "all_domains_completed"
            events.append(f"{utc_now()} all pending domains completed")
            break

        if time.time() >= work_deadline:
            run_info["reason"] = "time_limit_reached"
            break

        domain = pending[0]
        outcome = process_domain(
            domain,
            root,
            data_dir,
            domains_file,
            state_file,
            work_deadline,
            args.min_stage_seconds,
            events,
        )

        # Refresh reports after every stage/domain transition.
        write_vuln_subs(data_dir, useful_dir)
        write_summary(data_dir, useful_dir, domains_file, run_info, last_run_path)

        if outcome == "time":
            run_info["reason"] = "time_limit_reached"
            break
        if outcome == "error":
            run_info["reason"] = "error"
            break
        if outcome == "done":
            continue

    run_info["finished_at"] = utc_now()
    write_vuln_subs(data_dir, useful_dir)
    write_summary(data_dir, useful_dir, domains_file, run_info, last_run_path)

    remaining_domains = read_domains(domains_file)
    print()
    print("========================================")
    print(f"Scan run finished: {run_info['reason']}")
    print(f"Pending domains : {len(remaining_domains)}")
    print(f"Next domain     : {remaining_domains[0] if remaining_domains else '(none)'}")
    print("========================================")

    return 1 if run_info["reason"] == "error" else 0


if __name__ == "__main__":
    sys.exit(main())
