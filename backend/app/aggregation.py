# aggregation.py
import numpy as np
import os
import tempfile
import json
from typing import List, Optional
import torch

# Assume organizations send updates as numpy .npz files where each weight array is stored
# OR as a torch state_dict saved via torch.save(state_dict, path)
# This function supports both.

def load_weights_from_file(path: str):
    # try numpy
    try:
        obj = np.load(path, allow_pickle=True)
        # return dict-like: key->numpy array
        arrays = {}
        for k in obj.files:
            arrays[k] = obj[k]
        return ("numpy", arrays)
    except Exception:
        pass
    # try torch
    try:
        sd = torch.load(path, map_location="cpu")
        # sd is a dict name->tensor
        # convert tensors to numpy
        npdict = {k: v.cpu().numpy() for k, v in sd.items()}
        return ("torch", npdict)
    except Exception as e:
        raise RuntimeError(f"Unsupported model format: {e}")

def federated_average(weight_dicts: List[dict], weights: Optional[List[float]] = None):
    # weight_dicts: list of dicts mapping key->numpy array
    if len(weight_dicts) == 0:
        raise ValueError("No updates to aggregate")
    keys = list(weight_dicts[0].keys())
    for d in weight_dicts:
        if set(d.keys()) != set(keys):
            raise ValueError("Mismatch in model keys between clients")
    n = len(weight_dicts)
    if weights is None:
        weights = [1.0 / n] * n
    weights = np.array(weights, dtype=float)
    weights = weights / np.sum(weights)

    aggregated = {}
    for k in keys:
        stacked = np.stack([d[k] for d in weight_dicts], axis=0)
        # weighted average along axis 0
        agg = np.tensordot(weights, stacked, axes=(0, 0))
        aggregated[k] = agg
    return aggregated

def apply_dp_noise(aggregated: dict, sigma: float = 0.0):
    # gaussian noise scaled to each parameter shape
    if sigma <= 0.0:
        return aggregated
    noisy = {}
    for k, v in aggregated.items():
        noise = np.random.normal(loc=0.0, scale=sigma, size=v.shape)
        noisy[k] = v + noise
    return noisy

def save_aggregated_as_torch_state(aggregated: dict, save_path: str):
    # convert to torch tensors and save state_dict
    import torch
    state = {k: torch.tensor(v) for k, v in aggregated.items()}
    torch.save(state, save_path)
    return save_path

# High-level driver:
def aggregate_update_files(file_paths: List[str], output_dir: str, dp_sigma: float = 0.0, weights: List[float] = None):
    # load all, unify format
    formats = []
    dicts = []
    for p in file_paths:
        fmt, d = load_weights_from_file(p)
        formats.append(fmt)
        dicts.append(d)
    # ensure all are compatible
    agg = federated_average(dicts, weights=weights)
    agg = apply_dp_noise(agg, sigma=dp_sigma)
    # save aggregated model as torch state
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, f"global_model_v{int(torch.time.time()):d}.pt")
    # use a timestamp-based version
    out_path = os.path.join(output_dir, "global_model_latest.pt")
    save_aggregated_as_torch_state(agg, out_path)
    return out_path