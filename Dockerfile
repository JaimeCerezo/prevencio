# syntax=docker/dockerfile:1
FROM --platform=linux/amd64 python:3.13-alpine

LABEL org.opencontainers.image.source="https://github.com/JaimeCerezo/prevencio"

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY alembic.ini entrypoint.sh ./
COPY app ./app
COPY migrations ./migrations

RUN adduser -D -H -u 10001 app
USER app

EXPOSE 8000
ENTRYPOINT ["./entrypoint.sh"]
