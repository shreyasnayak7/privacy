import requests
import torch
import time
import os

from trainer import train_local_model
from privacy import add_dp_noise
from model import SimpleModel
import config

os.makedirs("models", exist_ok=True)


def download_global_model():

    url = f"{config.SERVER_URL}/models/latest"

    r = requests.get(url)

    if r.status_code == 200:

        with open(config.MODEL_PATH, "wb") as f:
            f.write(r.content)

        return True

    return False


def train_model():

    local_model_path = train_local_model(config.MODEL_PATH)

    model = SimpleModel()

    model.load_state_dict(torch.load(local_model_path))

    model = add_dp_noise(model)

    torch.save(model.state_dict(), local_model_path)

    return local_model_path


def upload_model_update(model_path):

    url = f"{config.SERVER_URL}/training/update"

    files = {"file": open(model_path, "rb")}

    data = {"org_name": config.ORG_NAME}

    r = requests.post(url, files=files, data=data)

    return r.status_code == 200


def run_training_cycle():

    print("Downloading global model...")

    if not download_global_model():
        print("Failed to download model")
        return

    print("Training locally...")

    local_model = train_model()

    print("Uploading model update...")

    if upload_model_update(local_model):
        print("Update sent successfully")
    else:
        print("Upload failed")


def start():

    while True:

        print("Checking for training round...")

        run_training_cycle()

        time.sleep(300)


if __name__ == "__main__":

    start()