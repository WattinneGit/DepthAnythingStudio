import numpy as np


class MeshGenerator:

    def __init__(self, scale=1.0, step=2):
        self.scale = scale
        self.step = step

    def generate(self, depth_map: np.ndarray):
        h, w = depth_map.shape

        vertices = []
        faces = []
        uvs = []

        for y in range(0, h - self.step, self.step):
            for x in range(0, w - self.step, self.step):

                z = float(depth_map[y, x]) * self.scale

                vertices.append((x, y, z))

                # UV normalisées
                uvs.append((x / w, y / h))

        grid_w = w // self.step

        for y in range((h // self.step) - 1):
            for x in range((w // self.step) - 1):

                i = y * grid_w + x

                faces.append((i, i + 1, i + grid_w))
                faces.append((i + 1, i + grid_w + 1, i + grid_w))

        return (
            np.array(vertices),
            np.array(faces),
            np.array(uvs)
        )