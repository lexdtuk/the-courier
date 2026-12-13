FROM python:3.9-slim

WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    numpy \
    pandas \
    scikit-learn \
    psutil

COPY . .

RUN mkdir -p /app/telemetry && chmod 777 /app/telemetry

USER nobody

CMD ["python", "-u", "main.py"]
