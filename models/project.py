from dataclasses import dataclass
from models.image_data import ImageData
from models.depth_map import DepthMap
from models.mesh import Mesh
import numpy as np

@dataclass
class Mesh:
    vertices: np.ndarray = None
    faces: np.ndarray = None
    
@dataclass
class Project:
    name: str = "Untitled"

    image: ImageData = None
    depth: DepthMap = None
    mesh: Mesh = None