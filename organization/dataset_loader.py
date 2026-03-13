import pandas as pd
import torch
from torch.utils.data import Dataset

class LocalDataset(Dataset):

    def __init__(self, path):
        data = pd.read_csv(path)

        self.X = torch.tensor(
            data.iloc[:, :-1].values, dtype=torch.float32
        )

        self.y = torch.tensor(
            data.iloc[:, -1].values, dtype=torch.long
        )

    def __len__(self):
        return len(self.X)

    def __getitem__(self, idx):
        return self.X[idx], self.y[idx]