import numpy as np


class MeshGenerator:

    def __init__(self, scale=1.0, step=2):
        """
        scale = profondeur Z
        step = réduction de résolution (performance)
        """
        self.scale = scale
        self.step = step

    def generate(self, depth_map: np.ndarray):
        """
        Convertit une depth map en mesh simple
        """

        h, w = depth_map.shape

        vertices = []
        faces = []

        # 🔹 création des vertices
        for y in range(0, h - self.step, self.step):
            for x in range(0, w - self.step, self.step):

                z = float(depth_map[y, x]) * self.scale

                vertices.append((x, y, z))

        # 🔹 création des faces (grille)
        grid_w = w // self.step

        for y in range((h // self.step) - 1):
            for x in range((w // self.step) - 1):

                i = y * grid_w + x

                # deux triangles par quad
                faces.append((i, i + 1, i + grid_w))
                faces.append((i + 1, i + grid_w + 1, i + grid_w))

        return np.array(vertices), np.array(faces)