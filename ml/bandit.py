import random

class EpsilonGreedyBandit:
    def __init__(self, models, epsilon=0.1):
        self.models = models
        self.epsilon = epsilon
        self.scores = {name: 0 for name in models}
        self.counts = {name: 0 for name in models}

    def select_model(self):
        # exploration
        if random.random() < self.epsilon:
            return random.choice(list(self.models.keys()))
        
        # exploitation
        best_model = max(self.scores, key=self.scores.get)
        return best_model

    def update(self, model_name, reward):
        self.counts[model_name] += 1

        n = self.counts[model_name]
        old_value = self.scores[model_name]

        # moyenne progressive
        self.scores[model_name] = old_value + (reward - old_value) / n