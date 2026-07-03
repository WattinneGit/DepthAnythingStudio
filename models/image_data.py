from dataclasses import dataclass
from PIL import Image


@dataclass
class ImageData:
    path: str
    image: Image.Image