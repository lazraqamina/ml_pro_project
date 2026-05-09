import psutil
from prometheus_client import Gauge

# =========================
# METRICS SYSTEM
# =========================
cpu_usage = Gauge("cpu_usage", "CPU usage %")
ram_usage = Gauge("ram_usage", "RAM usage %")
accuracy_metric = Gauge("accuracy", "Model accuracy")


# =========================
# UPDATE SYSTEM METRICS
# =========================
def update_system_metrics():
    cpu_usage.set(psutil.cpu_percent())
    ram_usage.set(psutil.virtual_memory().percent)


# =========================
# UPDATE ML METRICS
# =========================
def update_ml_metrics(accuracy):
    accuracy_metric.set(accuracy)