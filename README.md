# Django Deployment Configs

> Battle-tested configuration files for deploying Django with **Nginx, Gunicorn, systemd, and Docker** — copy, adjust, ship.

Stop hunting through blog posts for that one `nginx` block or `systemd` unit. This repo collects clean, commented, production-oriented config files you can drop into your own deployment.

📘 **Each file is explained in depth at [django-deployment.com](https://django-deployment.com)** — start with the [Deploy hub](https://django-deployment.com/deploy).

## What's inside

| Path | Purpose |
| --- | --- |
| [`nginx/django.conf`](nginx/django.conf) | Nginx reverse proxy: TLS-ready, static/media serving, gzip, security headers. |
| [`gunicorn/gunicorn.conf.py`](gunicorn/gunicorn.conf.py) | Gunicorn worker, timeout, and logging configuration. |
| [`systemd/gunicorn.service`](systemd/gunicorn.service) | Run Gunicorn as a managed systemd service with auto-restart. |
| [`systemd/gunicorn.socket`](systemd/gunicorn.socket) | Socket activation for Gunicorn. |
| [`docker/Dockerfile`](docker/Dockerfile) | Multi-stage, non-root production image. |
| [`docker/docker-compose.yml`](docker/docker-compose.yml) | Web + Nginx + Postgres stack. |
| [`env/.env.example`](env/.env.example) | 12-factor environment variable template. |

## Usage

These are templates — review every value before using them. Replace placeholders like `example.com`, `/path/to/your/project`, and `youruser`/`yourgroup` with your real settings.

### Nginx (system package)

```bash
sudo cp nginx/django.conf /etc/nginx/sites-available/django.conf
sudo ln -s /etc/nginx/sites-available/django.conf /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

### systemd + Gunicorn

```bash
sudo cp systemd/gunicorn.socket /etc/systemd/system/
sudo cp systemd/gunicorn.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now gunicorn.socket
```

### Docker

```bash
cp env/.env.example .env   # then edit
docker compose -f docker/docker-compose.yml up --build
```

## Related

- 🚀 First production deploy → [django-deployment.com/deploy](https://django-deployment.com/deploy)
- 🔧 Hitting a 502 or static-file issue? → [django-deployment.com/fix-issues](https://django-deployment.com/fix-issues)
- ✅ Final review → [django-deployment.com/production-checklist](https://django-deployment.com/production-checklist)

## License

Released under the [MIT License](LICENSE).
