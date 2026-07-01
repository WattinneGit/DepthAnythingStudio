import numpy as np
import trimesh
import cv2
from utils.logger import get_logger

logger = get_logger()


class MeshGenerator:

    def __init__(self):
        pass

    # =========================
    # CLEAN DEPTH
    # =========================
    def clean_depth(self, depth):

        depth = cv2.GaussianBlur(depth, (5, 5), 0)

        depth = cv2.normalize(depth, None, 0, 1, cv2.NORM_MINMAX)

        return depth

    # =========================
    # DOWNSAMPLE
    # =========================
    def downsample(self, depth, step=2):

        return depth[::step, ::step]

    # =========================
    # DEPTH → MESH
    # =========================
    def depth_to_mesh(self, depth, scale=0.1, step=2):

        depth = self.clean_depth(depth)
        depth = self.downsample(depth, step)

        h, w = depth.shape

        vertices = []

        # vertices
        for y in range(h):
            for x in range(w):
                z = depth[y, x] * scale
                vertices.append([x, y, z])

        vertices = np.array(vertices)

        faces = []

        def idx(x, y):
            return y * w + x

        for y in range(h - 1):
            for x in range(w - 1):

                i1 = idx(x, y)
                i2 = idx(x + 1, y)
                i3 = idx(x, y + 1)
                i4 = idx(x + 1, y + 1)

                faces.append([i1, i3, i2])
                faces.append([i2, i3, i4])

        mesh = trimesh.Trimesh(vertices=vertices, faces=faces)

        # =========================
        # LAPLACIAN SMOOTHING (SIMPLE)
        # =========================
        mesh = self.smooth_mesh(mesh)

        logger.info("Mesh v0.6 généré ✔")

        return mesh

    # =========================
    # SMOOTHING
    # =========================
    def smooth_mesh(self, mesh, iterations=1):

        vertices = mesh.vertices.copy()

        for _ in range(iterations):

            new_vertices = vertices.copy()

            for i in range(len(vertices)):

                neighbors = mesh.vertex_neighbors[i]

                if len(neighbors) == 0:
                    continue

                avg = np.mean(vertices[list(neighbors)], axis=0)

                new_vertices[i] = 0.5 * vertices[i] + 0.5 * avg

            vertices = new_vertices

        mesh.vertices = vertices

        return mesh

    # =========================
    # EXPORT
    # =========================
    def export_obj(self, mesh, path):
        mesh.export(path)
        logger.info(f"OBJ exporté: {path}")

    def export_glb(self, mesh, path):
        mesh.export(path)
        logger.info(f"GLB exporté: {path}")