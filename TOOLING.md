# Tooling & Versions (Day 1)

**Verified:** 2026-12-02
**Workstation:** Linux (WSL2) — `/home/jay/projects/project-1/se-prod`

## Docker
- `docker --version`: `Docker version 29.10.1, build c48360f`
- `docker compose version`: `Docker Compose version v5.8.1`
- `docker run --rm hello-world`: Verified (`Hello from Docker!`)

### Pre-Loaded Lab Images (`docker images`)
| Repository | Tag | Image ID | Disk Usage | Content Size |
|---|---|---|---|---|
| `gophish/gophish` | `latest` | `8a57cd171999` | 377MB | 133MB |
| `hello-world` | `latest` | `1e4c05b897a7` | 25.9kB | 9.49kB |
| `mailhog/mailhog` | `latest` | `8d76a3d4ffa3` | 572MB | 146MB |
| `meridian-target` | `latest` | `9eec54b83288` | 102MB | 28.8MB |
| `nginx` | `alpine` | `7fc0fb4af7bf` | 103MB | 29.7MB |

## CLI Toolchain
- **Git:** `git version 2.56.1`
- **Python (venv `.venv/`):** `Python 3.14.10`
- **curl:** `curl 8.23.0 (x86_64-pc-linux-gnu) libcurl/8.23.0 OpenSSL/4.1.1 zlib/1.4 brotli/1.2.1 zstd/1.6.0 libidn2/2.3.8 libpsl/0.21.5 libssh2/1.11.1 nghttp2/1.71.0 ngtcp2/1.26.0 nghttp3/1.19.0 mit-krb5/1.22.2`
- **dig:** `DiG 9.20.31`
- **exiftool:** `13.55`
- **theHarvester:** `theHarvester 5.0.0`
- **Graphviz (`dot`):** `dot - graphviz version 16.1.2 (0)`

## Python Packages (`.venv`, see `tooling-pip-freeze.txt`)
- `beautifulsoup4`: `4.15.0`
- `matplotlib`: `3.11.2`
- `numpy`: `2.5.5`
- `pandas`: `3.1.2`
- `pillow`: `13.0.0`
- `requests`: `2.34.2`
