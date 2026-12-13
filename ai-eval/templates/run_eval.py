#!/usr/bin/env python3
"""Run a JSONL case set against a compatible chat-completions endpoint.

Standard library only (Python 3.8+). Works with local servers (llama.cpp, vLLM,
Ollama, ...) and cloud APIs. Writes a self-contained results folder:

    config.json    settings used (no secrets)
    traces.jsonl   one record per case and repeat: request, output, latency, tokens, checks
    summary.json   pass rates, high-severity slice, latency and token stats, any-pass / all-pass
    report.md      short human-readable table

Environment (flags override):
    EVAL_BASE_URL   e.g. http://localhost:8080/v1   (default http://localhost:8080/v1)
    EVAL_API_KEY    bearer token; may be empty for local servers
    EVAL_MODEL      model id sent in the request

Case fields: id, prompt, checks (required); system, category, tags, severity ("high"
marks the high-severity slice), origin, split (optional).
Check types: equals, contains, not_contains, regex, not_regex, json_valid,
json_keys, json_equals, max_words. Optional "ci": true makes text comparisons case-insensitive.
"""

import argparse
import hashlib
import math
from urllib.parse import urlsplit
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone


def load_cases(path, split=None):
    cases, seen = [], set()
    with open(path, encoding="utf8") as handle:
        for number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                case = json.loads(line, parse_constant=reject_constant)
                validate(case)
            except (ValueError, re.error) as exc:
                raise SystemExit("%s line %d: invalid case: %s" % (path, number, exc))
            for field in ("id", "prompt", "checks"):
                if field not in case:
                    raise SystemExit("%s line %d: missing field %r" % (path, number, field))
            if case["id"] in seen:
                raise SystemExit("%s line %d: duplicate id %r" % (path, number, case["id"]))
            seen.add(case["id"])
            if split and case.get("split", "dev") != split:
                continue
            cases.append(case)
    return cases


def validate(case):
    def text(value):
        return isinstance(value, str) and bool(value.strip())

    if not isinstance(case, dict) or not all(text(case.get(k)) for k in ("id", "prompt")):
        raise ValueError("expected an object with nonempty id and prompt")
    if case.get("severity", "normal") not in ("high", "normal") or case.get("split", "dev") not in (
        "dev",
        "holdout",
    ):
        raise ValueError("invalid severity or split")
    if not text(case.get("category", "other")) or not isinstance(case.get("system", ""), str):
        raise ValueError("invalid category or system")
    if not isinstance(case.get("checks"), list) or not case["checks"]:
        raise ValueError("checks must be a nonempty list")
    for check in case["checks"]:
        if not isinstance(check, dict) or not isinstance(check.get("ci", False), bool):
            raise ValueError("invalid check or ci flag")
        kind, value = check.get("type"), check.get("value")
        if kind in ("equals", "contains", "not_contains") and text(value):
            continue
        if kind in ("regex", "not_regex") and text(check.get("pattern")):
            re.compile(check["pattern"], re.I if check.get("ci") else 0)
            continue
        if kind == "max_words" and type(value) is int and value > 0:
            continue
        keys = check.get("keys")
        if kind == "json_keys" and isinstance(keys, list) and keys and all(map(text, keys)):
            continue
        if kind == "json_valid" or (kind == "json_equals" and "value" in check):
            continue
        raise ValueError("invalid check type or arguments: %r" % kind)


def reject_constant(value):
    raise ValueError(value)


def run_check(check, output):
    """Return (passed, detail) for one deterministic check."""
    kind = check.get("type")
    ci = bool(check.get("ci"))
    text = output.strip()
    if ci:
        text = text.lower()

    def want(key="value"):
        value = str(check.get(key, ""))
        return value.lower() if ci else value

    if kind == "equals":
        return text == want().strip(), "expected %r" % want()
    if kind == "contains":
        return want() in text, "expected substring %r" % want()
    if kind == "not_contains":
        return want() not in text, "forbidden substring %r" % want()
    if kind in ("regex", "not_regex"):
        flags = re.I if ci else 0
        found = re.search(check.get("pattern", ""), output.strip(), flags) is not None
        return (found if kind == "regex" else not found), "pattern %r" % check.get("pattern")
    if kind in ("json_valid", "json_keys", "json_equals"):
        try:
            data = json.loads(output, parse_constant=reject_constant)
        except ValueError:
            return False, "output is not valid JSON"
        if kind == "json_valid":
            return True, "valid JSON"
        if kind == "json_equals":
            return json.dumps(data, sort_keys=True) == json.dumps(
                check["value"], sort_keys=True
            ), "compare parsed JSON"
        keys = check.get("keys", [])
        if not isinstance(data, dict):
            return False, "JSON is not an object"
        missing = [key for key in keys if key not in data]
        return not missing, "missing keys %s" % missing if missing else "all keys present"
    if kind == "max_words":
        count = len(output.split())
        return count <= int(check.get("value", 0)), "%d words, limit %s" % (
            count,
            check.get("value"),
        )
    return False, "unknown check type %r" % kind


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def call_endpoint(args, case):
    messages = []
    if case.get("system"):
        messages.append({"role": "system", "content": case["system"]})
    messages.append({"role": "user", "content": case["prompt"]})
    body = {
        "model": args.model,
        "messages": messages,
        "temperature": args.temperature,
        "max_tokens": args.max_tokens,
    }
    if args.seed is not None:
        body["seed"] = args.seed
    headers = {"Content-Type": "application/json"}
    if args.api_key:
        headers["Authorization"] = "Bearer " + args.api_key
    url = args.base_url.rstrip("/") + "/chat/completions"
    request = urllib.request.Request(
        url, data=json.dumps(body).encode("utf8"), headers=headers, method="POST"
    )
    started = time.perf_counter()
    try:
        with urllib.request.build_opener(NoRedirect).open(
            request, timeout=args.timeout
        ) as response:
            payload = json.loads(response.read().decode("utf8"))
    except (urllib.error.URLError, OSError, ValueError) as exc:
        return {
            "messages": messages,
            "output": "",
            "latency_s": time.perf_counter() - started,
            "usage": {},
            "error": str(exc),
        }
    latency = time.perf_counter() - started
    try:
        output = payload["choices"][0]["message"]["content"]
        if not isinstance(output, str) or not output.strip():
            raise TypeError
        usage = payload.get("usage") or {}
        if not isinstance(usage, dict):
            usage = {}
        usage = {
            k: usage[k]
            for k in ("prompt_tokens", "completion_tokens")
            if type(usage.get(k)) is int and usage[k] >= 0
        }
    except (KeyError, IndexError, TypeError, AttributeError):
        return {
            "messages": messages,
            "output": "",
            "latency_s": latency,
            "usage": {},
            "error": "unexpected response shape",
        }
    return {
        "messages": messages,
        "output": output,
        "latency_s": latency,
        "usage": usage,
        "error": None,
    }


def percentile(values, fraction):
    if not values:
        return None
    ordered = sorted(values)
    index = min(len(ordered) - 1, math.ceil(fraction * len(ordered)) - 1)
    return ordered[index]


def rate(passed, total):
    return round(passed / total, 4) if total else None


def summarize(records, cases, args):
    by_case = {}
    for record in records:
        by_case.setdefault(record["case_id"], []).append(record)
    severity = {case["id"]: case.get("severity", "normal") for case in cases}
    category = {case["id"]: case.get("category", "uncategorized") for case in cases}

    def block(case_ids):
        runs = [r for cid in case_ids for r in by_case.get(cid, [])]
        passed = sum(1 for r in runs if r["passed"])
        all_pass = sum(
            1 for cid in case_ids if by_case.get(cid) and all(r["passed"] for r in by_case[cid])
        )
        any_pass = sum(1 for cid in case_ids if any(r["passed"] for r in by_case.get(cid, [])))
        return {
            "cases": len(case_ids),
            "runs": len(runs),
            "passed_runs": passed,
            "pass_rate": rate(passed, len(runs)),
            "all_pass_rate": rate(all_pass, len(case_ids)),
            "any_pass_rate": rate(any_pass, len(case_ids)),
            "failing_case_ids": sorted(
                cid
                for cid in case_ids
                if not all(r["passed"] for r in by_case.get(cid, [{"passed": False}]))
            ),
        }

    all_ids = [case["id"] for case in cases]
    high_ids = [cid for cid in all_ids if severity[cid] == "high"]
    latencies = [r["latency_s"] for r in records if not r["error"]]
    prompt_tokens = sum((r["usage"].get("prompt_tokens") or 0) for r in records)
    completion_tokens = sum((r["usage"].get("completion_tokens") or 0) for r in records)
    timed = sum(
        r["latency_s"] for r in records if not r["error"] and r["usage"].get("completion_tokens")
    )
    decoded = sum((r["usage"].get("completion_tokens") or 0) for r in records if not r["error"])
    per_repeat = []
    for repeat in range(args.repeat):
        runs = [r for r in records if r["repeat"] == repeat]
        per_repeat.append(rate(sum(1 for r in runs if r["passed"]), len(runs)))
    cost = None
    complete = all(len(r["usage"]) == 2 and not r["error"] for r in records)
    if complete and args.price_in is not None and args.price_out is not None:
        cost = round(
            (prompt_tokens * (args.price_in or 0) + completion_tokens * (args.price_out or 0))
            / 1e6,
            6,
        )
    return {
        "model": args.model,
        "repeats": args.repeat,
        "n_cases": len(cases),
        "overall": block(all_ids),
        "high_severity": block(high_ids),
        "by_category": {
            cat: block([cid for cid in all_ids if category[cid] == cat])
            for cat in sorted(set(category.values()))
        },
        "pass_rate_per_repeat": per_repeat,
        "errors": sum(1 for r in records if r["error"]),
        "latency_s": {
            "p50": percentile(latencies, 0.5),
            "p95": percentile(latencies, 0.95),
            "mean": round(statistics.mean(latencies), 4) if latencies else None,
        },
        "tokens": {
            "prompt": prompt_tokens if complete else None,
            "completion": completion_tokens if complete else None,
            "mean_completion_per_run": round(completion_tokens / len(records), 2)
            if complete and records
            else None,
        },
        "end_to_end_tokens_per_s": round(decoded / timed, 2) if timed and complete else None,
        "estimated_cost": cost,
    }


def fmt(value):
    return "n/a" if value is None else str(value)


def write_report(path, summary):
    overall, high = summary["overall"], summary["high_severity"]
    lines = [
        "# Eval run: %s" % summary["model"],
        "",
        "Cases: %d · Repeats: %d · Errors: %d"
        % (summary["n_cases"], summary["repeats"], summary["errors"]),
        "",
        "| Slice | Cases | Pass rate | All-pass | Any-pass | Failing cases |",
        "| --- | --- | --- | --- | --- | --- |",
        "| Overall | %d | %s | %s | %s | %s |"
        % (
            overall["cases"],
            fmt(overall["pass_rate"]),
            fmt(overall["all_pass_rate"]),
            fmt(overall["any_pass_rate"]),
            ", ".join(overall["failing_case_ids"]) or "none",
        ),
        "| High severity | %d | %s | %s | %s | %s |"
        % (
            high["cases"],
            fmt(high["pass_rate"]),
            fmt(high["all_pass_rate"]),
            fmt(high["any_pass_rate"]),
            ", ".join(high["failing_case_ids"]) or "none",
        ),
        "",
        "Latency p50 / p95 (s): %s / %s · Completion tokens: %s · End-to-end tok/s: %s · Est. cost: %s"
        % (
            fmt(summary["latency_s"]["p50"]),
            fmt(summary["latency_s"]["p95"]),
            summary["tokens"]["completion"],
            fmt(summary["end_to_end_tokens_per_s"]),
            fmt(summary["estimated_cost"]),
        ),
        "",
    ]
    with open(path, "w", encoding="utf8") as handle:
        handle.write("\n".join(lines))


def build_parser():
    parser = argparse.ArgumentParser(
        description="Run a JSONL case set against an OpenAI-compatible chat-completions endpoint."
    )
    parser.add_argument("--cases", required=True, help="path to a JSONL case file")
    parser.add_argument(
        "--out", default="results/run", help="results folder to create (default: results/run)"
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("EVAL_BASE_URL", "http://localhost:8080/v1"),
        help="endpoint base URL (env EVAL_BASE_URL)",
    )
    parser.add_argument(
        "--api-key",
        default=os.environ.get("EVAL_API_KEY", ""),
        help="bearer token (env EVAL_API_KEY)",
    )
    parser.add_argument(
        "--model", default=os.environ.get("EVAL_MODEL", ""), help="model id (env EVAL_MODEL)"
    )
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--max-tokens", type=int, default=512, dest="max_tokens")
    parser.add_argument("--seed", type=int, default=None, help="seed, if the server supports it")
    parser.add_argument(
        "--repeat", type=int, default=1, help="runs per case, for variance (any-pass / all-pass)"
    )
    parser.add_argument(
        "--timeout", type=float, default=120.0, help="per-request timeout in seconds"
    )
    parser.add_argument(
        "--split",
        choices=["dev", "holdout"],
        default="dev",
        help="only run cases with this split (default split is dev)",
    )
    parser.add_argument(
        "--price-in",
        type=float,
        default=None,
        dest="price_in",
        help="price per million prompt tokens, for cost estimate",
    )
    parser.add_argument(
        "--price-out",
        type=float,
        default=None,
        dest="price_out",
        help="price per million completion tokens",
    )
    parser.add_argument(
        "--fail-under",
        type=float,
        default=None,
        dest="fail_under",
        help="exit 1 if overall pass rate is below this (0-1)",
    )
    parser.add_argument(
        "--fail-on-high",
        action="store_true",
        dest="fail_on_high",
        help="exit 1 if any high-severity case fails",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        dest="dry_run",
        help="validate the case file and print the plan; make no requests",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    cases = load_cases(args.cases, args.split)
    if not cases:
        raise SystemExit("no cases to run")
    if args.repeat < 1 or args.max_tokens < 1 or args.timeout <= 0:
        raise SystemExit("repeat, max-tokens and timeout must be positive")
    for v in (args.temperature, args.timeout, args.price_in, args.price_out, args.fail_under):
        if v is not None and (not math.isfinite(v) or v < 0):
            raise SystemExit("expected finite nonnegative values")
    if args.fail_under is not None and args.fail_under > 1:
        raise SystemExit("fail-under must be between 0 and 1")
    if args.fail_on_high and not any(c.get("severity") == "high" for c in cases):
        raise SystemExit("no high-severity cases in selected split")
    url = urlsplit(args.base_url)
    if (
        url.scheme not in ("http", "https")
        or not url.hostname
        or url.username is not None
        or url.query
        or url.fragment
    ):
        raise SystemExit("use a base URL without credentials, query or fragment")
    if args.dry_run:
        print(
            "dry run: %d cases x %d repeats = %d requests to %s (model %r)"
            % (len(cases), args.repeat, len(cases) * args.repeat, args.base_url, args.model)
        )
        return 0
    if not args.model:
        raise SystemExit("set --model or EVAL_MODEL")
    if args.api_key and not (
        args.base_url == os.getenv("EVAL_BASE_URL") or "--base-url" in (argv or sys.argv[1:])
    ):
        raise SystemExit("set an explicit endpoint when using an API key")
    if (
        args.api_key
        and url.scheme == "http"
        and url.hostname not in ("localhost", "127.0.0.1", "::1")
    ):
        raise SystemExit("use HTTPS for remote API keys")
    try:
        os.makedirs(args.out, mode=0o700)
    except FileExistsError:
        raise SystemExit("choose a new --out directory")
    config = {k: v for k, v in vars(args).items() if k != "api_key"}
    config["api_key_set"] = bool(args.api_key)
    config["cases_sha256"] = hashlib.sha256(json.dumps(cases, sort_keys=True).encode()).hexdigest()
    config["started"] = datetime.now(timezone.utc).isoformat()
    with open(os.path.join(args.out, "config.json"), "w", encoding="utf8") as handle:
        json.dump(config, handle, indent=2)
    records = []
    with open(os.path.join(args.out, "traces.jsonl"), "w", encoding="utf8") as traces:
        for repeat in range(args.repeat):
            for case in cases:
                result = call_endpoint(args, case)
                outcomes = []
                for check in case["checks"]:
                    passed, detail = run_check(check, result["output"])
                    outcomes.append({"type": check["type"], "passed": passed, "detail": detail})
                record = {
                    "case_id": case["id"],
                    "repeat": repeat,
                    "severity": case.get("severity", "normal"),
                    "request": {"model": args.model, "messages": result["messages"]},
                    "output": result["output"],
                    "latency_s": round(result["latency_s"], 4),
                    "usage": result["usage"],
                    "error": result["error"],
                    "checks": outcomes,
                    "passed": result["error"] is None and all(o["passed"] for o in outcomes),
                }
                records.append(record)
                traces.write(json.dumps(record) + "\n")
                print(
                    "%-12s run %d  %s%s"
                    % (
                        case["id"],
                        repeat + 1,
                        "PASS" if record["passed"] else "FAIL",
                        "  (error: %s)" % record["error"] if record["error"] else "",
                    )
                )
    summary = summarize(records, cases, args)
    with open(os.path.join(args.out, "summary.json"), "w", encoding="utf8") as handle:
        json.dump(summary, handle, indent=2)
    write_report(os.path.join(args.out, "report.md"), summary)
    print(
        "overall pass rate: %s · high severity: %s · results in %s"
        % (
            fmt(summary["overall"]["pass_rate"]),
            fmt(summary["high_severity"]["pass_rate"]),
            args.out,
        )
    )
    code = 2 if summary["errors"] else 0
    if (
        args.fail_under is not None
        and summary["overall"]["passed_runs"] / len(records) < args.fail_under
    ):
        print("FAIL: overall pass rate below %s" % args.fail_under, file=sys.stderr)
        code = code or 1
    if args.fail_on_high and summary["high_severity"]["failing_case_ids"]:
        print(
            "FAIL: high-severity failures: %s"
            % ", ".join(summary["high_severity"]["failing_case_ids"]),
            file=sys.stderr,
        )
        code = code or 1
    return code


if __name__ == "__main__":
    sys.exit(main())
