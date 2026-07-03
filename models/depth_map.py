import numpy as np
from dataclasses import dataclass


@dataclass
class DepthMap:
    data: np.ndarray