FROM python:3.11-slim
WORKDIR /app
COPY apps/api/requirements.txt /app/requirements.txt
COPY packages/mimir-core /app/packages/mimir-core
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY apps/api /app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
