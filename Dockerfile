FROM python:3.11-slim

WORKDIR /app


ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1


RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*


COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv


COPY pyproject.toml uv.lock .
COPY README.md .
COPY email_to_podcast_converter ./email_to_podcast_converter


RUN uv sync --frozen --no-install-project


RUN mkdir -p /app/emails /app/podcasts /app/data


ENTRYPOINT ["python", "-m", "src/agent/main.py"]
