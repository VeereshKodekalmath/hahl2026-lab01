# ============================================================
# Stage 1: builder
# ============================================================
FROM python:3.12-slim AS builder

WORKDIR /build

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# ============================================================
# Stage 2: runtime
# ============================================================
FROM python:3.12-slim

COPY --from=builder /install /usr/local

RUN useradd --create-home --uid 1000 --shell /bin/bash user

WORKDIR /app

COPY --chown=user:user app.py .
COPY --chown=user:user healthcheck.py .

HEALTHCHECK --interval=5s --timeout=3s --start-period=10s --retries=2 \
  CMD ["python", "healthcheck.py"]

USER user

EXPOSE 5000

CMD ["python", "app.py"]