import math
from river import tree, neighbors, linear_model, drift


# =========================
# UCB1 BANDIT (choix modèle)
# =========================
class UCB1:
    def __init__(self, arms):
        self.arms = arms
        self.counts = {a: 0 for a in arms}
        self.values = {a: 0.0 for a in arms}
        self.total = 0

    def select(self):
        self.total += 1

        # exploration obligatoire
        for a in self.arms:
            if self.counts[a] == 0:
                return a

        ucb_values = {}

        for a in self.arms:
            bonus = math.sqrt(2 * math.log(self.total) / self.counts[a])
            ucb_values[a] = self.values[a] + bonus

        return max(ucb_values, key=ucb_values.get)

    def update(self, arm, reward):
        self.counts[arm] += 1
        n = self.counts[arm]
        self.values[arm] += (reward - self.values[arm]) / n


# =========================
# AUTO ML ENGINE
# =========================
class AutoMLEngine:
    def __init__(self):

        # modèles ML streaming
        self.models = {
            "ht": tree.HoeffdingTreeClassifier(),
            "knn": neighbors.KNNClassifier(),
            "sgd": linear_model.LogisticRegression()
        }

        self.bandit = UCB1(list(self.models.keys()))
        self.drift_detector = drift.ADWIN()

        self.active_model = None
        self.last_accuracy = 0

    # =========================
    # PREDICT
    # =========================
    def predict(self, x):

        self.active_model = self.bandit.select()
        model = self.models[self.active_model]

        pred = model.predict_one(x)

        return self.active_model, pred

    # =========================
    # UPDATE / LEARNING
    # =========================
    def update(self, x, y, y_pred):

        rewards = {}

        # entraîner tous les modèles
        for name, model in self.models.items():

            pred = model.predict_one(x)
            model.learn_one(x, y)

            reward = 1 if pred == y else 0
            rewards[name] = reward

            self.bandit.update(name, reward)

        # reward du modèle actif
        self.last_accuracy = rewards.get(self.active_model, 0)

        # =========================
        # DRIFT DETECTION
        # =========================
        self.drift_detector.update(self.last_accuracy)

        if self.drift_detector.change_detected:
            print("⚠️ DRIFT DETECTED → reset models")

            # reset models
            self.models = {
                "ht": tree.HoeffdingTreeClassifier(),
                "knn": neighbors.KNNClassifier(),
                "sgd": linear_model.LogisticRegression()
            }

            # reset bandit
            self.bandit = UCB1(list(self.models.keys()))