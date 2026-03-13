import torch
from torch.utils.data import DataLoader
from model import SimpleModel
from dataset_loader import LocalDataset
import config

def train_local_model(global_model_path):

    model = SimpleModel()

    model.load_state_dict(torch.load(global_model_path))

    dataset = LocalDataset(config.DATASET_PATH)

    loader = DataLoader(
        dataset,
        batch_size=config.BATCH_SIZE,
        shuffle=True
    )

    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=config.LEARNING_RATE
    )

    loss_fn = torch.nn.CrossEntropyLoss()

    model.train()

    for epoch in range(config.TRAINING_EPOCHS):

        for X, y in loader:

            optimizer.zero_grad()

            output = model(X)

            loss = loss_fn(output, y)

            loss.backward()

            optimizer.step()

    torch.save(model.state_dict(), config.LOCAL_MODEL_PATH)

    return config.LOCAL_MODEL_PATH