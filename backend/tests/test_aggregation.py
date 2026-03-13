# test_aggregation.py
import numpy as np
from backend.app.aggregation import federated_average

def test_federated_average_simple():
    d1 = {"w": np.array([1.0, 2.0]), "b": np.array([0.5])}
    d2 = {"w": np.array([3.0, 4.0]), "b": np.array([1.5])}
    agg = federated_average([d1, d2], weights=[0.5, 0.5])
    assert np.allclose(agg["w"], np.array([2.0, 3.0]))
    assert np.allclose(agg["b"], np.array([1.0]))