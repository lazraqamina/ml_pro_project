import psutil
import time


class SystemMetrics:

    def __init__(self):
        self.summary = {
            "total_steps": 0,
            "total_errors": 0
        }

    # CPU
    def get_cpu(self):
        return psutil.cpu_percent(interval=1)

    # RAM
    def get_ram(self):
        return psutil.virtual_memory().percent

    # UPDATE (simulation AutoML)
    def update(self, step, model, error=0, reward=1):
        self.summary["total_steps"] += 1
        self.summary["total_errors"] += error

    # ACCURACY
    def get_current_accuracy(self):
        if self.summary["total_steps"] == 0:
            return 0.0
        return 1 - (self.summary["total_errors"] / self.summary["total_steps"])

    # LATENCY (fake simple version)
    def get_average_latency(self):
        return 12.5  # plus tard connecté au vrai système

    # SNAPSHOT (IMPORTANT POUR STREAMLIT)
    def snapshot(self):
        return {
            "accuracy": self.get_current_accuracy(),
            "latency": self.get_average_latency(),
            "step": self.summary["total_steps"],
            "cpu": self.get_cpu(),
            "ram": self.get_ram()
        }


# TEST SIMPLE
if __name__ == "__main__":

    metrics = SystemMetrics()

    for i in range(10):

        metrics.update(i, "ht", error=0)

        data = metrics.snapshot()

        print("CPU:", data["cpu"], "%")
        print("RAM:", data["ram"], "%")
        print("Accuracy:", data["accuracy"])
        print("Steps:", data["step"])
        print("-----")

        time.sleep(1)