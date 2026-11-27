# Unit 9 Production Run — session3_cost

- Target URL: `http://127.0.0.1:8000`
- Server: `gunicorn` (PID `94162`)
- Timestamp: 2026-11-27T08:30:44+00:00
- Peak RSS before model load: `36.91 MiB` (`detector_loaded=False`)
- Peak RSS after model load: `850.81 MiB` (`detector_loaded=True`)

## Operational Criteria Verdicts

| Criterion | Target | Measured | Verdict |
|---|---|---|---|
| U9-1. Gunicorn startup & /health | `server=gunicorn`, `<2000 ms`, `rate_limiting=true` | `server=gunicorn`, `25.19 ms`, `rss_mb=36.91` | **PASS** |
| U9-2. Cold vs. warm /submit latency | Cold `<30000 ms`, warm max `<2500 ms`, warm mean `<1000 ms` | Cold `4674.74 ms` (`cold_start=True`), warm mean `46.88 ms`, warm max `59.37 ms` | **PASS** |
| U9-3. Full-request logging & /metrics | `100%` `X-Response-Time-Ms`, `/metrics` populated | Headers `100%`, `requests_total=29`, `request_log_entries=252` | **PASS** |

## Per-Request Breakdown

| Step | Status | Wall (ms) | Header `X-Response-Time-Ms` | Model (ms) | Style (ms) | Guess / Note |
|---|---|---|---|---|---|---|
| `GET /health` (pre) | 200 | 25.19 | 10.26 | — | — | `detector_loaded=False` |
| `POST /ping` | 200 | 2.83 | 0.33 | — | — | `ok=True` |
| `POST /submit` (cold) | 200 | 4679.94 | 4675.64 | 4673.67 | 0.56 | `guess=unsure`, `cold_start=True` |
| `POST /submit` (human_1) | 200 | 63.53 | 59.89 | 58.74 | 0.15 | `guess=unsure`, `score=0.6034` |
| `POST /submit` (human_2) | 200 | 57.79 | 54.84 | 53.74 | 0.1 | `guess=unsure`, `score=0.5448` |
| `POST /submit` (human_3) | 200 | 45.34 | 43.39 | 42.61 | 0.08 | `guess=human`, `score=0.2669` |
| `POST /submit` (unsure_1) | 200 | 43.93 | 41.98 | 41.16 | 0.09 | `guess=unsure`, `score=0.427` |
| `POST /submit` (unsure_2) | 200 | 53.39 | 51.2 | 50.37 | 0.08 | `guess=human`, `score=0.2981` |
| `POST /submit` (ai_1) | 200 | 46.07 | 43.73 | 42.8 | 0.15 | `guess=unsure`, `score=0.5798` |
| `POST /submit` (ai_2) | 200 | 44.28 | 42.16 | 41.3 | 0.1 | `guess=unsure`, `score=0.6459` |
| `POST /submit` (ai_3) | 200 | 49.88 | 47.72 | 46.59 | 0.1 | `guess=unsure`, `score=0.3736` |
| `POST /submit` (human_4) | 200 | 46.89 | 44.77 | 43.91 | 0.09 | `guess=unsure`, `score=0.5244` |
| `POST /submit` (ai_4) | 200 | 45.79 | 43.65 | 42.81 | 0.08 | `guess=unsure`, `score=0.3588` |
| `POST /appeal` | 200 | 4.72 | 2.49 | — | — | `status=under_review` |
| `POST /submit` (empty 400) | 400 | 2.06 | 0.45 | — | — | `error=bad_request` |
| `POST /submit` (oversized 413) | 413 | 2.35 | 0.67 | — | — | `error=payload_too_large` |
| `GET /health` (post) | 200 | 4.78 | 3.38 | — | — | `rss_mb=850.81` |

## Rate Limit Burst Under Gunicorn

`200 200 200 200 200 200 200 200 200 200 429 429`

## What It Costs (10 Warm Runs — Seconds of Compute)

- Cost metric: **seconds of compute** (`$0.00` API spend — local `gpt2` + stylometry on CPU)
- Runs measured: `10` warm `POST /submit` calls
- Average server compute time per run: `0.0469 s` (`46.88 ms`)
- Average end-to-end HTTP wall time per run: `0.0497 s`
- Individual server run durations (s): `0.0594, 0.0544, 0.0430, 0.0416, 0.0508, 0.0433, 0.0417, 0.0472, 0.0444, 0.0432`

## Live `/health` (post-load)

```json
{
  "detector_loaded": true,
  "detector_model": "gpt2",
  "log_entries": 724,
  "model_load_ms": 4673.67,
  "ok": true,
  "pid": 94162,
  "rate_limiting": true,
  "request_log_entries": 252,
  "requests_total": 28,
  "rss_mb": 850.81,
  "server": "gunicorn",
  "uptime_seconds": 22.7
}
```

## Live `/metrics`

```json
{
  "audit_summary": {
    "appeals_total": 49,
    "decisions_by_guess": {
      "ai": 43,
      "human": 157,
      "unsure": 334
    },
    "decisions_total": 534,
    "rejections_by_reason": {
      "malformed_json": 10,
      "missing_or_empty_text": 87,
      "payload_too_large": 11,
      "rate_limited": 22,
      "text_too_short": 11
    },
    "rejections_total": 141,
    "total_entries": 724
  },
  "detector_loaded": true,
  "detector_model": "gpt2",
  "model_load_ms": 4673.67,
  "pid": 94162,
  "rate_limiting": true,
  "rss_mb": 850.81,
  "server": "gunicorn",
  "session": {
    "requests_total": 29,
    "route_counts": {
      "/appeal": 1,
      "/health": 2,
      "/ping": 1,
      "/submit": 25
    },
    "status_counts": {
      "200": 25,
      "400": 1,
      "413": 1,
      "429": 2
    },
    "submit_latency_ms": {
      "cold_count": 1,
      "cold_ms": 4675.64,
      "mean_model_ms": 265.32,
      "mean_style_ms": 0.09,
      "warm": {
        "count": 20,
        "max_ms": 59.89,
        "mean_ms": 45.76,
        "min_ms": 41.98,
        "p50_ms": 44.37,
        "p95_ms": 54.84
      }
    }
  },
  "uptime_seconds": 22.71
}
```
