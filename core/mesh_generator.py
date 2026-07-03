import numpy as np
import logging

import numpy as np
import logging


def smooth_depth(depth, iterations=1):

    depth = depth.copy()

    for _ in range(iterations):
        depth[1:-1, 1:-1] = (
            depth[1:-1, 1:-1] +
            depth[:-2, 1:-1] +
            depth[2:, 1:-1] +
            depth[1:-1, :-2] +
            depth[1:-1, 2:]
        ) / 5.0

    return depth

class MeshGenerator:

    def generate(self, depth):
        
        depth = smooth_depth(depth, iterations=2)

        logging.info("Generating mesh from depth")

        h, w = depth.shape

        vertices = []
        faces = []

        # création vertices
        step = 2  # augmente pour plus de perf

        for y in range(0, h, step):
            for x in range(0, w, step):        
                z = depth[y, x]
                vertices.append((x, y, z))

        vertices = np.array(vertices)

        # création faces (grille)
        def idx(x, y):
            return y * w + x

        for y in range(0, h - step, step):
            for x in range(0, w - step, step):
                v1 = idx(x, y)
                v2 = idx(x + 1, y)
                v3 = idx(x, y + 1)
                v4 = idx(x + 1, y + 1)

                faces.append((v1, v2, v3))
                faces.append((v2, v4, v3))

        faces = np.array(faces)

        logging.info(f"Mesh generated: {len(vertices)} vertices, {len(faces)} faces")

        return vertices, faces
        
