from river import tree
from river import neighbors
from river import linear_model


class ModelManager:
    def __init__(self):
        # Liste des modèles
        self.models = {
            "ht": tree.HoeffdingTreeClassifier(),
            "knn": neighbors.KNNClassifier(),
            "sgd": linear_model.LogisticRegression()
        }

    def predict(self, x):
        """Faire des prédictions avec tous les modèles"""
        predictions = {}

        for name, model in self.models.items():
            try:
                predictions[name] = model.predict_one(x)
            except Exception:
                predictions[name] = None  # si pas encore entraîné

        return predictions

    def learn(self, x, y):
        """Entraîner tous les modèles"""
        for model in self.models.values():
            model.learn_one(x, y)