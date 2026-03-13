import torch
import numpy as np

def add_dp_noise(model, sigma=0.01):

    with torch.no_grad():
        for param in model.parameters():
            noise = torch.normal(
                mean=0,
                std=sigma,
                size=param.size()
            )

            param.add_(noise)

    return model