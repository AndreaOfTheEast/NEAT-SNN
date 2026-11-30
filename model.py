import numpy as np
import random

class Network:
    def __init__(self, n_size = 0, thresholds = [], presynapse = [], postsynapse = [], weights = [], beta = 0.1):
        self.voltages       = np.zeros(n_size)
        self.noise          = np.zeros(n_size)
        self.thresholds     = np.ones(n_size) if len(thresholds) == 0 else np.array(thresholds)
        self.spikes         = np.zeros(n_size)
        self.beta           = beta
        self.presynapse     = np.array(presynapse, dtype=np.int32)
        self.postsynapse    = np.array(postsynapse, dtype=np.int32)
        self.weights        = np.array(weights)

        self.record_list = { 
            "voltages" : [],
            "spikes" : [],
            "thresholds" : [],
        }

    def update(self):
        self.record()

        repolarization_mask = self.spikes == 1
        hyperpolarization_mask = self.voltages >= 1.0

        self.voltages[hyperpolarization_mask] = -0.5
        threshold_mask = self.voltages >= self.thresholds

        self.spikes[repolarization_mask] = 0
        self.spikes[threshold_mask] = 1
        self.voltages[threshold_mask] = 1.5

        contributions = self.spikes[self.presynapse] * self.weights
        delta = np.bincount(self.postsynapse, weights=contributions, minlength=self.voltages.shape[0])

        pos_volt = self.voltages >= 0
        neg_volt = self.voltages < 0

        self.voltages += delta
        self.voltages[pos_volt] = (self.voltages[pos_volt] - abs(self.voltages[pos_volt]) * self.beta)
        self.voltages[neg_volt] = (self.voltages[neg_volt] + abs(self.voltages[neg_volt]) * self.beta)

    def record(self):
        self.record_list["voltages"].append(self.voltages)
        self.record_list["spikes"].append(self.spikes)
        self.record_list["thresholds"].append(self.thresholds)


class Vector2:
    def __init__(self, x : float, y : float) -> None:
        self.x = x
        self.y = y

    def __add__(self, other):
        if isinstance(other, Vector2):
            return Vector2(self.x + other.x, self.y + other.y)
        return NotImplemented
    
class Muscle:
    def __init__(self) -> None:
        pass

class Perception:
    def __init__(self) -> None:
        pass
        
class Genes:
    def __init__(self) -> None:
        self.neuron_n = 0
        self.thresholds = []
        self.presynapse = []
        self.postsynapse = []
        self.weights = []
        self.inputs = []
        self.outputs = []

class Agent:
    def __init__(self, genes: Genes) -> None:
        self.position = Vector2(0, 0)
        self.genes = genes

        self.network = Network(
            n_size=self.genes.neuron_n, 
            thresholds=self.genes.thresholds, 
            presynapse=self.genes.presynapse,
            postsynapse=self.genes.postsynapse,
            weights=self.genes.weights
            )