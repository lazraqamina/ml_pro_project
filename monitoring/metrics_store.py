"""
System Metrics Monitoring Module - CLEAN PRO VERSION
"""

import time
from collections import deque, Counter
from typing import Dict, List, Optional
from datetime import datetime
import json


class SystemMetrics:
    """Real-time metrics tracker for AutoML system"""

    def __init__(self, window_size: int = 100):

        self.window_size = window_size

        # Storage
        self.steps = []
        self.errors = []
        self.rewards = []
        self.latencies = []
        self.models = []

        # Sliding windows
        self.error_window = deque(maxlen=window_size)

        # Timing
        self.start_time = time.time()
        self.last_time = None

        # Stats
        self.total_errors = 0
        self.total_steps = 0
        self.total_reward = 0.0

    # =========================
    # UPDATE METRICS
    # =========================
    def update(self, step: int, model: str, error: int, reward: float):

        now = time.time()

        latency = None
        if self.last_time:
            latency = (now - self.last_time) * 1000

        self.last_time = now

        # Store values
        self.steps.append(step)
        self.errors.append(error)
        self.rewards.append(reward)
        self.models.append(model)

        self.error_window.append(error)

        if latency:
            self.latencies.append(latency)

        # Update counters
        self.total_steps = step
        self.total_errors += error
        self.total_reward += reward

    # =========================
    # ACCURACY
    # =========================
    def get_accuracy(self):

        if self.total_steps == 0:
            return 0.0

        return 1 - (self.total_errors / self.total_steps)

    def get_window_accuracy(self):

        if len(self.error_window) == 0:
            return 0.0

        return 1 - (sum(self.error_window) / len(self.error_window))

    # =========================
    # LATENCY
    # =========================
    def get_latency(self):

        if not self.latencies:
            return 0.0

        return sum(self.latencies) / len(self.latencies)

    # =========================
    # MODEL DISTRIBUTION
    # =========================
    def get_model_distribution(self):

        return dict(Counter(self.models))

    # =========================
    # LIVE SNAPSHOT (FOR STREAMLIT)
    # =========================
    def snapshot(self):

        return {
            "step": self.total_steps,
            "accuracy": self.get_accuracy(),
            "window_accuracy": self.get_window_accuracy(),
            "latency": self.get_latency(),
            "errors": self.total_errors,
            "reward": self.total_reward,
            "models": self.get_model_distribution(),
            "runtime_sec": time.time() - self.start_time
        }

    # =========================
    # SAVE
    # =========================
    def save(self, path="logs/metrics.json"):

        data = self.snapshot()

        with open(path, "w") as f:
            json.dump(data, f, indent=2)

    # =========================
    # RESET
    # =========================
    def reset(self):

        self.__init__(self.window_size)

    # =========================
    # DEBUG
    # =========================
    def __repr__(self):

        return f"Metrics(step={self.total_steps}, acc={self.get_accuracy():.3f})"