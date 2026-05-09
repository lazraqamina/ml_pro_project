from fastapi import FastAPI
from ml.automl import AutoMLEngine

app = FastAPI(title="AutoML Streaming API")

# =========================
# INIT ENGINE
# =========================
model = AutoMLEngine()


# =========================
# HOME
# =========================
@app.get("/")
def home():
    return {"status": "AutoML API running 🚀"}


# =========================
# PREDICT
# =========================
@app.post("/predict")
def predict(x: float = 0.0, y: int = 0):

    X = {"x": x}

    # prédiction
    model_name, y_pred = model.predict(X)

    # update apprentissage
    model.update(X, y, y_pred)

    return {
        "model_used": model_name,
        "prediction": y_pred,
        "true": y
    }


# =========================
# METRICS
# =========================
@app.get("/metrics")
def metrics():

    return {
        "active_model": model.active_model,
        "accuracy": model.last_accuracy
    }


# =========================
# HEALTH CHECK
# =========================
@app.get("/health")
def health():
    return {"status": "OK", "service": "AutoML API"}