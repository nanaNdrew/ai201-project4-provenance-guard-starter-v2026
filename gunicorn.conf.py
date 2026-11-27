"""
Gunicorn configuration for Provenance Guard (Unit 9 — Path B local production).

Start with:
    gunicorn -c gunicorn.conf.py app:app

Single worker + multiple threads keeps one copy of GPT-2 (~550 MB weights +
PyTorch runtime) in memory instead of multiplying RAM across worker processes,
and keeps Flask-Limiter's in-memory counters consistent across requests.
"""

import os

_host = os.getenv("HOST", "0.0.0.0")
_port = os.getenv("PORT", "5000")

bind = f"{_host}:{_port}"
workers = int(os.getenv("GUNICORN_WORKERS", "1"))
threads = int(os.getenv("GUNICORN_THREADS", "4"))
worker_class = "gthread"
timeout = int(os.getenv("GUNICORN_TIMEOUT", "120"))
graceful_timeout = 30
keepalive = 5

accesslog = "-"
errorlog = "-"
loglevel = os.getenv("GUNICORN_LOG_LEVEL", "info")
capture_output = True
