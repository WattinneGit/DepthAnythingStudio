import numpy as np
from dataclasses import dataclass


@dataclass
class Mesh:
    vertices: np.ndarray
    faces: np.ndarray
    uvs: np.ndarray