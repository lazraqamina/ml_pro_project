import time
import random
import signal
import sys
import math
from collections import deque

from prometheus_client import start_http_server, Gauge
from river import linear_model, neighbors, tree, metrics
from river.drift import ADWIN

# =========================
# 🛑 STOP PROPRE
# =========================
def stop(sig, frame):
    print("\n🛑 Arrêt propre AutoML")
    sys.exit(0)

signal.signal(signal.SIGINT, stop)

# =========================
# 📡 PROMETHEUS METRICS
# =========================
accuracy_metric = Gauge("ml_accuracy", "Model accuracy")
cpu_metric = Gauge("system_cpu", "CPU usage")
ram_metric = Gauge("system_ram", "RAM usage")
switch_metric = Gauge("ml_model_switch_total", "Model switches")
drift_metric = Gauge("ml_drift", "Drift detection")

# =========================
# 🚀 SERVER
# =========================
start_http_server(8000)
print("🚀 Metrics running on http://localhost:8000/metrics")

# =========================
# 🤖 MODELS
# =========================
models = {
    "SGD": linear_model.LogisticRegression(),
    "kNN": neighbors.KNNClassifier(n_neighbors=3),
    "HT": tree.HoeffdingTreeClassifier()
}

# =========================
# 🧠 STATE
# =========================
current_model_name = "SGD"
model = models[current_model_name]

metric = metrics.Accuracy()
adwin = ADWIN()

switches = 0

# =========================
# 📦 WINDOW (10K)
# =========================
window = deque(maxlen=10000)

# =========================
# 🎯 BANDIT UCB1
# =========================
scores = {"SGD": 1, "kNN": 1, "HT": 1}
counts = {"SGD": 1, "kNN": 1, "HT": 1}

def select_model():
    total = sum(counts.values())
    best_model = None
    best_score = -1

    for m in scores:
        ucb = scores[m] / counts[m] + math.sqrt(2 * math.log(total) / counts[m])
        if ucb > best_score:
            best_score = ucb
            best_model = m

    return best_model

# =========================
# 📊 STREAM DATA
# =========================
def get_stream_data():
    x = {
        "x1": random.random(),
        "x2": random.random(),
        "x3": random.random()
    }
    y = 1 if (x["x1"] + x["x2"]) > 1 else 0
    return x, y

# =========================
# 🔁 LOOP
# =========================
while True:

    x, y = get_stream_data()

    # prediction
    y_pred = model.predict_one(x)

    if y_pred is not None:
        metric.update(y, y_pred)

    model.learn_one(x, y)

    acc = metric.get()
    if acc is None:
        acc = 0

    # =========================
    # 📦 WINDOW 10K
    # =========================
    window.append(acc)
    avg_acc = sum(window) / len(window)

    # =========================
    # ⚠ DRIFT (ADWIN REAL)
    # =========================
    adwin.update(1 - acc)
    drift_detected = int(adwin.drift_detected)

    # =========================
    # 🧠 UPDATE BANDIT SCORE
    # =========================
    scores[current_model_name] += acc
    counts[current_model_name] += 1

    # =========================
    # 🔄 MODEL SWITCH (UCB1 + DRIFT)
    # =========================
    if drift_detected or avg_acc < 0.65:

        switches += 1

        current_model_name = select_model()
        model = models[current_model_name]
        metric = metrics.Accuracy()

        print(f"🔄 MODEL SWITCH → {current_model_name}")

    # =========================
    # 💻 SYSTEM SIMULATION
    # =========================
    cpu = random.randint(10, 90)
    ram = random.randint(20, 95)

    # =========================
    # 📡 PROMETHEUS
    # =========================
    accuracy_metric.set(acc)
    cpu_metric.set(cpu)
    ram_metric.set(ram)
    switch_metric.set(switches)
    drift_metric.set(drift_detected)

    # =========================
    # 🧪 LOGS
    # =========================
    print(
        f"acc={acc:.3f} | avg={avg_acc:.3f} | "
        f"cpu={cpu}% | ram={ram}% | "
        f"drift={drift_detected} | model={current_model_name} | switch={switches}"
    )

    time.sleep(2)