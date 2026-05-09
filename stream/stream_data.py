import pandas as pd
import time

class DataStream:

    def __init__(self, path):
        self.data = pd.read_csv(path)

    def stream(self):

        for _, row in self.data.iterrows():

            x = row.drop("label").to_dict()

            y = row["label"]

            yield x, y

            time.sleep(0.01)