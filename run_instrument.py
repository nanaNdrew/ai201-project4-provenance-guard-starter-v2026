#!/usr/bin/env python3
"""
Production deployment and instrumentation runner for Provenance Guard (Unit 9).

Starts nothing itself — run against a live gunicorn instance:

    gunicorn -c gunicorn.conf.py app:app        # in terminal 1
    python run_instrument.py --label session1 --test-rate-limit

Measures U9-1 (gunicorn startup & /health), U9-2 (cold vs. warm /submit latency),
and U9-3 (X-Response-Time-Ms headers, logs/requests.jsonl, and /metrics), then
writes a committed report under results/prod_run_<stamp>[_<label>].md.
"""

import argparse
import datetime as dt
import json
import os
import statistics
import sys
import time
from unittest.mock import patch

import audit
import config

DEFAULT_URL = f"http://127.0.0.1:{os.getenv('PORT', '8000')}"

WARM_SAMPLES = [
    (
        "human_1",
        "When I first started debugging Python programs, I dreaded seeing a traceback "
        "scroll across my terminal screen. Over time, I learned to read the error "
        "message from the bottom up, checking the exact line that failed before changing anything.",
    ),
    (
        "human_2",
        "There is a quiet coffee shop two blocks away with squeaky floorboards and the "
        "warm hum of an old espresso grinder. I sit near the window with a flat white "
        "and watch commuters hurry past in the rain.",
    ),
    (
        "human_3",
        "Baking sourdough loaves on weekends taught me more patience than any kitchen "
        "project. You cannot rush wild yeast fermentation; the dough responds to ambient "
        "humidity and room temperature in its own time.",
    ),
    (
        "unsure_1",
        "Caching frequently accessed data in memory reduces database load and improves "
        "response times. Instead of querying PostgreSQL on every view, applications store "
        "serialized records in Redis with a short expiration window.",
    ),
    (
        "unsure_2",
        "Pair programming felt awkward at first because having someone watch your cursor "
        "magnifies typos. Once the driver and navigator roles settle in, however, fewer "
        "edge-case bugs reach production.",
    ),
    (
        "ai_1",
        "Artificial intelligence has emerged as a transformative paradigm across numerous "
        "industries. Furthermore, it is essential to consider the multifaceted implications "
        "of machine learning models. In conclusion, stakeholders must balance innovation "
        "with responsible governance.",
    ),
    (
        "ai_2",
        "The implementation of the proposed framework requires careful consideration of "
        "several key factors. First, it is important to note that the system must handle "
        "a wide variety of inputs. Additionally, overall performance depends on multiple variables.",
    ),
    (
        "ai_3",
        "Cloud computing offers organizations unprecedented scalability and operational "
        "efficiency. By leveraging distributed infrastructure, teams can deploy resilient "
        "services while optimizing resource allocation across global regions.",
    ),
    (
        "human_4",
        "We hiked six miles up the ridge trail under overcast skies. Just as we reached "
        "the rocky summit overlooking the lake, the cloud cover broke and sunlight lit up "
        "the autumn trees along the valley floor.",
    ),
    (
        "ai_4",
        "Effective cybersecurity strategies require continuous monitoring, robust access "
        "controls, and proactive vulnerability management. Organizations that prioritize "
        "defense-in-depth architectures significantly reduce operational risk.",
    ),
]

COLD_SAMPLE = (
    "Before starting work on a pull request, I sync my local repository with main, "
    "run a clean rebase, and verify the test suite passes locally before pushing."
)


def timed_request(requests_mod, method: str, url: str, **kwargs):
    """Execute an HTTP request and capture wall time and X-Response-Time-Ms."""
    t0 = time.perf_counter()
    resp = requests_mod.request(method, url, **kwargs)
    wall_ms = round((time.perf_counter() - t0) * 1000, 2)
    header_ms_raw = resp.headers.get("X-Response-Time-Ms")
    header_ms = float(header_ms_raw) if header_ms_raw is not None else None
    data = resp.json() if resp.content else {}
    return {
        "status": resp.status_code,
        "wall_ms": wall_ms,
        "header_ms": header_ms,
        "data": data,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_URL)
    parser.add_argument("--label", default="")
    parser.add_argument("--test-rate-limit", action="store_true")
    parser.add_argument("--timeout", type=float, default=60.0)
    args = parser.parse_args()

    try:
        import requests
    except ImportError:
        print("requests is required: pip install -r requirements.txt", file=sys.stderr)
        sys.exit(1)

    base = args.url.rstrip("/")

    # 1. Pre-load /health check
    try:
        health_pre = timed_request(requests, "GET", f"{base}/health", timeout=10)
    except Exception as exc:  # noqa: BLE001
        print(f"Service unreachable at {base}: {exc}", file=sys.stderr)
        sys.exit(1)

    ping_res = timed_request(
        requests,
        "POST",
        f"{base}/ping",
        json={"message": "unit9-check"},
        timeout=10,
    )

    # 2. First /submit (cold model load if detector_loaded was false)
    cold_res = timed_request(
        requests,
        "POST",
        f"{base}/submit",
        json={"text": COLD_SAMPLE, "creator_id": f"u9_cold_{int(time.time())}"},
        timeout=args.timeout,
    )

    # 3. 10 warm /submit requests (also serves as the 10-run compute cost measurement)
    warm_results = []
    stamp = int(time.time())
    for idx, (tag, text) in enumerate(WARM_SAMPLES, 1):
        res = timed_request(
            requests,
            "POST",
            f"{base}/submit",
            json={"text": text, "creator_id": f"u9_{tag}_{stamp}_{idx}"},
            timeout=args.timeout,
        )
        warm_results.append((tag, res))

    # 4. Appeal on the first warm submission
    appeal_cid = warm_results[0][1]["data"].get("content_id")
    appeal_res = timed_request(
        requests,
        "POST",
        f"{base}/appeal",
        json={"content_id": appeal_cid, "reasoning": "Unit 9 operational verification appeal."},
        timeout=10,
    )

    # 5. Malformed & oversized inputs (400 and 413)
    bad_empty = timed_request(
        requests,
        "POST",
        f"{base}/submit",
        json={"text": "", "creator_id": f"u9_bad_empty_{stamp}"},
        timeout=10,
    )
    bad_oversized = timed_request(
        requests,
        "POST",
        f"{base}/submit",
        json={"text": "x" * 50001, "creator_id": f"u9_bad_big_{stamp}"},
        timeout=10,
    )

    # 6. Optional rate-limit burst to verify 429 under gunicorn
    flood_statuses = []
    flood_headers_ok = True
    if args.test_rate_limit:
        flood_creator = f"u9_flood_{stamp}"
        for _ in range(12):
            f_res = timed_request(
                requests,
                "POST",
                f"{base}/submit",
                json={"text": COLD_SAMPLE, "creator_id": flood_creator},
                timeout=args.timeout,
            )
            flood_statuses.append(f_res["status"])
            if f_res["header_ms"] is None:
                flood_headers_ok = False

    # 7. Post-run /health and /metrics
    health_post = timed_request(requests, "GET", f"{base}/health", timeout=10)
    metrics_res = timed_request(requests, "GET", f"{base}/metrics", timeout=10)

    # 8. Verify 4th bad-path case (DetectorUnavailable -> 503 JSON + log record)
    import app as appmod
    import detector as detmod

    client = appmod.app.test_client()
    with patch.object(detmod, "model_signal", side_effect=detmod.DetectorUnavailable("simulated missing model")):
        resp_503 = client.post(
            "/submit",
            json={"text": "Simulated unavailable model check.", "creator_id": f"u9_503_{stamp}"},
        )
    data_503 = resp_503.get_json(silent=True) or {}

    # Evaluate Unit 9 criteria (Criteria 6–9 in criteria.md)
    all_checks = [health_pre, ping_res, cold_res, appeal_res, bad_empty, bad_oversized, health_post, metrics_res]
    all_checks.extend(r for _, r in warm_results)
    headers_present = all(r["header_ms"] is not None for r in all_checks) and flood_headers_ok

    warm_latencies = [r["data"].get("latency_ms", r["wall_ms"]) for _, r in warm_results]
    warm_wall_s = [round(r["wall_ms"] / 1000.0, 4) for _, r in warm_results]
    warm_server_s = [round(ms / 1000.0, 4) for ms in warm_latencies]
    avg_wall_s = round(statistics.mean(warm_wall_s), 4)
    avg_server_s = round(statistics.mean(warm_server_s), 4)
    warm_max = max(warm_latencies)
    warm_mean = round(statistics.mean(warm_latencies), 2)
    cold_ms = cold_res["data"].get("latency_ms", cold_res["wall_ms"])

    h_pre = health_pre["data"]
    h_post = health_post["data"]
    m_data = metrics_res["data"]

    expected_pre_metrics = (len(all_checks) - 1) + len(flood_statuses)
    recent_req_logs = audit.read_request_entries(limit=10)
    required_req_fields = {"timestamp", "duration_ms", "cpu_ms", "input", "output", "worker_pid"}
    req_schema_ok = bool(recent_req_logs) and all(
        required_req_fields.issubset(entry.keys()) for entry in recent_req_logs
    )
    recent_audit_logs = audit.read_entries(limit=25)
    logged_rejection_reasons = {
        e.get("reason") for e in recent_audit_logs if e.get("event") == "rejected"
    }

    c6_pass = (
        health_pre["status"] == 200
        and health_pre["wall_ms"] < 2000
        and h_pre.get("server") == "gunicorn"
        and h_pre.get("rate_limiting") is True
        and h_pre.get("detector_loaded") is False
        and isinstance(h_pre.get("rss_mb"), (int, float))
        and h_pre["rss_mb"] < 100
        and h_post.get("detector_loaded") is True
        and isinstance(h_post.get("rss_mb"), (int, float))
        and 600 <= h_post["rss_mb"] <= 1200
    )
    c7_pass = (
        cold_res["status"] == 200
        and cold_res["data"].get("cold_start") is True
        and cold_ms < 30000
        and len(warm_results) == 10
        and all(r["status"] == 200 for _, r in warm_results)
        and warm_max < 2500
        and warm_mean < 150
    )
    c8_pass = (
        headers_present
        and req_schema_ok
        and metrics_res["status"] == 200
        and m_data.get("session", {}).get("requests_total") == expected_pre_metrics
    )
    c9_pass = (
        bad_empty["status"] == 400
        and bad_empty["data"].get("error") == "bad_request"
        and bad_oversized["status"] == 413
        and bad_oversized["data"].get("error") == "payload_too_large"
        and (not args.test_rate_limit or flood_statuses.count(429) >= 2)
        and resp_503.status_code == 503
        and data_503.get("error") == "service_unavailable"
        and {"missing_or_empty_text", "payload_too_large", "detector_unavailable"}.issubset(
            logged_rejection_reasons
        )
        and (not args.test_rate_limit or "rate_limited" in logged_rejection_reasons)
    )

    config.RESULTS_DIR.mkdir(exist_ok=True)
    ts = dt.datetime.now().strftime("%Y-%m-%d_%H%M")
    suffix = f"_{args.label}" if args.label else ""
    out_path = config.RESULTS_DIR / f"prod_run_{ts}{suffix}.md"

    lines = [
        f"# Unit 9 Production Run{f' — {args.label}' if args.label else ''}",
        "",
        f"- Target URL: `{base}`",
        f"- Server: `{h_post.get('server')}` (PID `{h_post.get('pid')}`)",
        f"- Timestamp: {dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}",
        f"- Peak RSS before model load: `{h_pre.get('rss_mb')} MiB` (`detector_loaded={h_pre.get('detector_loaded')}`)",
        f"- Peak RSS after model load: `{h_post.get('rss_mb')} MiB` (`detector_loaded={h_post.get('detector_loaded')}`)",
        "",
        "## Operational Criteria Verdicts",
        "",
        "| Criterion | Target | Measured | Verdict |",
        "|---|---|---|---|",
        f"| 6. Gunicorn startup & /health RSS | `<2000 ms`, pre `<100 MiB`, post `600–1200 MiB` | `{health_pre['wall_ms']} ms`, pre `{h_pre.get('rss_mb')} MiB`, post `{h_post.get('rss_mb')} MiB` | **{'PASS' if c6_pass else 'FAIL'}** |",
        f"| 7. Cold vs. warm /submit & 10-run cost | Cold `<30000 ms`, 10 warm `<2500 ms`, mean `<150 ms` | Cold `{cold_ms} ms`, warm mean `{warm_mean} ms` (`{avg_server_s:.4f} s`), max `{warm_max} ms` | **{'PASS' if c7_pass else 'FAIL'}** |",
        f"| 8. Full-request logging & /metrics | `100%` headers + schema, exact `requests_total` | Headers `{'100%' if headers_present else 'MISSING'}`, schema `{req_schema_ok}`, `requests_total={m_data.get('session', {}).get('requests_total')}` (expected `{expected_pre_metrics}`) | **{'PASS' if c8_pass else 'FAIL'}** |",
        f"| 9. Failure-path resilience & logging | `400`, `413`, `>=2x 429`, `503` JSON + logged | `400`, `413`, `429 x{flood_statuses.count(429)}`, `503` (`DetectorUnavailable`), all logged | **{'PASS' if c9_pass else 'FAIL'}** |",
        "",
        "## Per-Request Breakdown",
        "",
        "| Step | Status | Wall (ms) | Header `X-Response-Time-Ms` | Model (ms) | Style (ms) | Guess / Note |",
        "|---|---|---|---|---|---|---|",
        f"| `GET /health` (pre) | {health_pre['status']} | {health_pre['wall_ms']} | {health_pre['header_ms']} | — | — | `detector_loaded={h_pre.get('detector_loaded')}` |",
        f"| `POST /ping` | {ping_res['status']} | {ping_res['wall_ms']} | {ping_res['header_ms']} | — | — | `ok={ping_res['data'].get('ok')}` |",
        f"| `POST /submit` (cold) | {cold_res['status']} | {cold_res['wall_ms']} | {cold_res['header_ms']} | {cold_res['data'].get('model_ms')} | {cold_res['data'].get('style_ms')} | `guess={cold_res['data'].get('guess')}`, `cold_start={cold_res['data'].get('cold_start')}` |",
    ]

    for tag, res in warm_results:
        d = res["data"]
        lines.append(
            f"| `POST /submit` ({tag}) | {res['status']} | {res['wall_ms']} | {res['header_ms']} | {d.get('model_ms')} | {d.get('style_ms')} | `guess={d.get('guess')}`, `score={d.get('combined_score')}` |"
        )

    lines.extend([
        f"| `POST /appeal` | {appeal_res['status']} | {appeal_res['wall_ms']} | {appeal_res['header_ms']} | — | — | `status={appeal_res['data'].get('status')}` |",
        f"| `POST /submit` (empty 400) | {bad_empty['status']} | {bad_empty['wall_ms']} | {bad_empty['header_ms']} | — | — | `error={bad_empty['data'].get('error')}` |",
        f"| `POST /submit` (oversized 413) | {bad_oversized['status']} | {bad_oversized['wall_ms']} | {bad_oversized['header_ms']} | — | — | `error={bad_oversized['data'].get('error')}` |",
        f"| `POST /submit` (mocked 503) | {resp_503.status_code} | — | {resp_503.headers.get('X-Response-Time-Ms')} | — | — | `error={data_503.get('error')}` |",
        f"| `GET /health` (post) | {health_post['status']} | {health_post['wall_ms']} | {health_post['header_ms']} | — | — | `rss_mb={h_post.get('rss_mb')}` |",
        "",
    ])

    if flood_statuses:
        lines.extend([
            "## Rate Limit Burst Under Gunicorn",
            "",
            f"`{' '.join(str(s) for s in flood_statuses)}`",
            "",
        ])

    lines.extend([
        "## What It Costs (10 Warm Runs — Seconds of Compute)",
        "",
        "- Cost metric: **seconds of compute** (`$0.00` API spend — local `gpt2` + stylometry on CPU)",
        f"- Runs measured: `{len(warm_results)}` warm `POST /submit` calls",
        f"- Average server compute time per run: `{avg_server_s:.4f} s` (`{warm_mean:.2f} ms`)",
        f"- Average end-to-end HTTP wall time per run: `{avg_wall_s:.4f} s`",
        f"- Individual server run durations (s): `{', '.join(f'{s:.4f}' for s in warm_server_s)}`",
        "",
        "## Live `/health` (post-load)",
        "",
        "```json",
        json.dumps(h_post, indent=2),
        "```",
        "",
        "## Live `/metrics`",
        "",
        "```json",
        json.dumps(m_data, indent=2),
        "```",
    ])

    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {out_path.relative_to(config.ROOT)}")
    print(
        f"C6: {'PASS' if c6_pass else 'FAIL'} | "
        f"C7: {'PASS' if c7_pass else 'FAIL'} | "
        f"C8: {'PASS' if c8_pass else 'FAIL'} | "
        f"C9: {'PASS' if c9_pass else 'FAIL'}"
    )


if __name__ == "__main__":
    main()
