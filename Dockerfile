# ── Stage 1: Node — build Tailwind CSS ──────────────────────────────────────
FROM node:20-alpine AS css-builder

WORKDIR /build
COPY package.json package-lock.json* ./
RUN npm ci

COPY tailwind.config.js ./
COPY static/src/ ./static/src/
COPY templates/ ./templates/
COPY core/ ./core/

RUN mkdir -p static/dist && \
    ./node_modules/.bin/tailwindcss \
      -i ./static/src/main.css \
      -o ./static/dist/main.css \
      --minify

# ── Stage 2: Python — production image ──────────────────────────────────────
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# System deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

# Python deps
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy project
COPY . .

# Pull in built CSS from Node stage
COPY --from=css-builder /build/static/dist/ ./static/dist/

# Collect static files
RUN python manage.py collectstatic --noinput

EXPOSE 8000

CMD ["gunicorn", "config.wsgi:application", \
     "--bind", "0.0.0.0:8000", \
     "--workers", "3", \
     "--timeout", "120", \
     "--access-logfile", "-", \
     "--error-logfile", "-"]
