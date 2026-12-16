FROM python:3.11.9-alpine3.20 AS builder

WORKDIR /app

RUN python3 -m venv /app/env

ENV PATH="/app/env/bin:$PATH"

COPY requirements.txt .

RUN apk add --no-cache gcc python3-dev musl-dev libffi-dev openssl-dev \
    && pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt


#second stage for building image with just necessary dependencies
FROM python:3.11.9-alpine3.20

WORKDIR /app

RUN adduser -D appuser

COPY --from=builder /app/env /app/env
COPY --chown=appuser:appuser . .

ENV PATH="/app/env/bin:$PATH" \
    PORT=8000 \
    PYTHONUNBUFFERED=1

USER appuser

EXPOSE ${PORT}

CMD ["sh", "-c", "exec uvicorn run:app --host 0.0.0.0 --port ${PORT}"]
