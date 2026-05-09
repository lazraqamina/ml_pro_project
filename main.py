from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import (
    Counter, Gauge, Histogram,
    generate_latest, CONTENT_TYPE_LATEST
)
import time
import psutil
import random

app = FastAPI(title="ML Observability API")

# =========================
# PROMETHEUS METRICS
# =========================
accuracy_gauge = Gauge("ml_accuracy", "ML accuracy")
drift_gauge = Gauge("ml_drift", "Drift detection (0/1)")
cpu_gauge = Gauge("system_cpu", "CPU usage")
ram_gauge = Gauge("system_ram", "RAM usage")

request_counter = Counter("api_requests_total", "Total requests")

latency_histogram = Histogram(
    "api_latency_seconds",
    "API latency"
)

model_switch_counter = Counter("ml_model_switch_total", "Model switches")


# =========================
# HOME
# =========================
@app.get("/")
def home():
    return {"status": "OK - ML system running"}


# =========================
# PREDICT ENDPOINT
# =========================
@app.get("/predict")
def predict():

    start = time.time()

    request_counter.inc()

    # 🔥 fake ML logic (remplace plus tard par ton AutoML)
    x = random.randint(1, 10)
    y_pred = 1 if x > 5 else 0

    accuracy = random.uniform(0.7, 0.99)
    drift = 0

    # system metrics
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent

    # Prometheus update
    accuracy_gauge.set(accuracy)
    drift_gauge.set(drift)
    cpu_gauge.set(cpu)
    ram_gauge.set(ram)

    # latency
    latency = time.time() - start
    latency_histogram.observe(latency)

    return {
        "x": x,
        "prediction": y_pred,
        "accuracy": accuracy,
        "drift": drift,
        "latency": latency
    }


# =========================
# PROMETHEUS ENDPOINT
# =========================
@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)