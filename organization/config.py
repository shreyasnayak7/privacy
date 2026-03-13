import os

SERVER_URL = os.getenv("SERVER_URL", "http://localhost:8000")
ORG_NAME = os.getenv("ORG_NAME", "Hospital_A")

DATASET_PATH = "data/dataset.csv"

MODEL_PATH = "models/global_model.pt"
LOCAL_MODEL_PATH = "models/local_model.pt"

TRAINING_EPOCHS = 5
BATCH_SIZE = 32
LEARNING_RATE = 0.001