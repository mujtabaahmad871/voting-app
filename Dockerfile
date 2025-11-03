# syntax=docker/dockerfile:1
FROM python:3.12-slim AS base
WORKDIR /app

# Faster, cleaner Python containers
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app
COPY app ./app

# Expose service port
EXPOSE 8080

# Run via Gunicorn (prod-ready WSGI)
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app.main:app"]