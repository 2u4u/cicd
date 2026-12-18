FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir Flask==3.0.3 gunicorn==22.0.0

COPY service/ ./service/

# OpenShift runs containers with a random non-root UID
RUN useradd --uid 1001 --gid 0 app && chown -R 1001:0 /app
USER 1001

ENV PORT=8000
EXPOSE 8000
CMD ["gunicorn", "--bind=0.0.0.0:8000", "--log-level=info", "service:app"]
