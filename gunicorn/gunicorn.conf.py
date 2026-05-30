"""Gunicorn configuration for Django.

Guide: https://django-deployment.com/optimize
"""
import multiprocessing

# Bind to a Unix socket shared with Nginx (matches systemd gunicorn.socket).
bind = "unix:/run/gunicorn.sock"

# Worker processes. A common starting point is (2 x cores) + 1 — measure and tune.
workers = multiprocessing.cpu_count() * 2 + 1

# Threads per worker (useful for I/O-bound workloads with the gthread worker).
threads = 2
worker_class = "gthread"

# Timeouts.
timeout = 30
graceful_timeout = 30
keepalive = 5

# Recycle workers to bound memory leaks.
max_requests = 1000
max_requests_jitter = 100

# Logging to stdout/stderr (captured by systemd's journal).
accesslog = "-"
errorlog = "-"
loglevel = "info"
