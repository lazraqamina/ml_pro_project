class DriftDetector:
    def __init__(self, threshold=0.05):
        self.threshold = threshold
        self.errors = []
        self.error_rate = 0.0

    def update(self, error):
        self.errors.append(error)

        # garder fenêtre glissante
        if len(self.errors) > 50:
            self.errors.pop(0)

        if len(self.errors) < 10:
            return False

        self.error_rate = sum(self.errors) / len(self.errors)

        return self.error_rate > self.threshold