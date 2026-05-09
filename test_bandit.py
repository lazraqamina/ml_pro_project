import random
from ml.bandit import EpsilonGreedyBandit

models = {
    "HT": None,
    "KNN": None,
    "SGD": None
}

bandit = EpsilonGreedyBandit(models)

for i in range(10):
    model = bandit.select_model()
    print("Model choisi:", model)

    reward = random.random()
    bandit.update(model, reward)