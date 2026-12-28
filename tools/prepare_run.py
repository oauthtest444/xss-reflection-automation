#!/usr/bin/env python3
"""Prepare a per-domain Hunter run from all-uniq-routs.txt."""

import argparse
import json
import os
import shutil
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit


def iso_utc(epoch):
    return datetime.fromtimestamp(epoch, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp-" + str(os.getpid()))
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def write_json(path, data):
    write_atomic(path, json.dumps(data, indent=2) + "\n")


def is_valid_http_url(raw):
    try:
        u = urlsplit(raw)
    except Exception:
        return False
    if u.scheme not in ("http", "https"):
        return False
    if not u.hostname:
        return False
    if any(ch.isspace() for ch in raw):
        return False
    return True


def main():
    parser = argparse.ArgumentParser(description="Prepare per-domain Hunter scan state.")
    parser.add_argument("--domain-dir", required=True, help="Per-domain data directory")
    parser.add_argument(
        "--input-file",
        default=None,
        help="Input URL file (default: <domain-dir>/all-uniq-routs.txt)",
    )
    parser.add_argument(
        "--deadline-epoch",
        type=float,
        default=None,
        help="Absolute Unix deadline (default: env RUN_DEADLINE_EPOCH)",
    )
    parser.add_argument("--reset", action="store_true", help="Reset cumulative tested state")
    args = parser.parse_args()

    domain_dir = Path(args.domain_dir).resolve()
    hunter_dir = domain_dir / "hunter"
    state_dir = hunter_dir / "state"
    run_dir = hunter_dir / "run"
    logs_dir = hunter_dir / "logs"
    input_file = Path(args.input_file).resolve() if args.input_file else domain_dir / "all-uniq-routs.txt"

    state_dir.mkdir(parents=True, exist_ok=True)
    logs_dir.mkdir(parents=True, exist_ok=True)
    if run_dir.exists():
        shutil.rmtree(run_dir, ignore_errors=True)
    run_dir.mkdir(parents=True, exist_ok=True)

    if args.reset:
        for name in ("dom-tested.txt", "msg-tested.txt", "progress.json", "remaining-urls.txt"):
            p = state_dir / name
            if p.exists():
                p.unlink()

    raw_lines = []
    if input_file.exists():
        raw_lines = input_file.read_text(encoding="utf-8", errors="replace").splitlines()

    valid = []
    seen = set()
    invalid = []
    duplicates = 0
    for idx, line in enumerate(raw_lines, 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if not is_valid_http_url(s):
            invalid.append(f"line {idx}: {s}")
            continue
        if s in seen:
            duplicates += 1
            continue
        seen.add(s)
        valid.append(s)

    canonical_urls = "\n".join(valid) + ("\n" if valid else "")
    write_atomic(run_dir / "submitted-urls.txt", canonical_urls)
    write_atomic(run_dir / "invalid-urls.txt", "\n".join(invalid) + ("\n" if invalid else ""))

    now = time.time()
    deadline_raw = args.deadline_epoch
    if deadline_raw is None:
        try:
            deadline_raw = float(os.environ.get("RUN_DEADLINE_EPOCH") or 0)
        except ValueError:
            deadline_raw = 0
    deadline_epoch = int(deadline_raw) if deadline_raw and deadline_raw > 0 else 0
    budget = max(0, deadline_epoch - int(now)) if deadline_epoch else 21300
    resumed = (state_dir / "dom-tested.txt").exists() or (state_dir / "msg-tested.txt").exists()

    started_at = iso_utc(now)
    run_info = {
        "startedAt": started_at,
        "startedEpoch": int(now),
        "budgetSeconds": budget,
        "deadlineEpoch": deadline_epoch,
        "resume": resumed,
        "urlsValid": len(valid),
        "urlsInvalid": len(invalid),
        "duplicatesRemoved": duplicates,
        "headersFilePresent": False,
        "authMode": "unauthenticated",
        "inputFile": str(input_file),
        "domainDir": str(domain_dir),
        "repository": os.environ.get("GITHUB_REPOSITORY", ""),
        "runId": os.environ.get("GITHUB_RUN_ID", ""),
        "runNumber": os.environ.get("GITHUB_RUN_NUMBER", ""),
        "runAttempt": os.environ.get("GITHUB_RUN_ATTEMPT", ""),
        "refName": os.environ.get("GITHUB_REF_NAME", ""),
        "sha": os.environ.get("GITHUB_SHA", ""),
        "actor": os.environ.get("GITHUB_ACTOR", ""),
    }
    write_json(run_dir / "run-info.json", run_info)

    github_env = os.environ.get("GITHUB_ENV")
    if github_env:
        env_lines = [
            f"RUN_DEADLINE_EPOCH={deadline_epoch}",
            f"RUN_BUDGET_SECONDS={budget}",
            f"RUN_STARTED_AT={started_at}",
            f"RUN_RESUME={'true' if resumed else 'false'}",
        ]
        with open(github_env, "a", encoding="utf-8") as fh:
            fh.write("\n".join(env_lines) + "\n")

    print(
        f"Hunter prepared: domain={domain_dir.name}, mode={'resume' if resumed else 'fresh'}, "
        f"urls={len(valid)}, invalid={len(invalid)}, duplicates={duplicates}, "
        f"auth=unauthenticated, budget={budget}s, deadline_epoch={deadline_epoch}"
    )


if __name__ == "__main__":
    main()
