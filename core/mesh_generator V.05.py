import numpy as np
import trimesh
import cv2
from utils.logger import get_logger

logger = get_logger()


class MeshGenerator:

    def __init__(self):
        pass

    def depth_to_pointcloud(self, depth, rgb=None, scale=0.1):

        h, w = depth.shape

        points = []
        colors = []

        for y in range(h):
            for x in range(w):

                z = depth[y, x] * scale

                # projection simple
                points.append([x, y, z])

                if rgb is not None:
                    colors.append(rgb[y, x] / 255.0)

        points = np.array(points)

        mesh = trimesh.points.PointCloud(points, colors=colors if rgb is not None else None)

        return mesh

    def depth_to_mesh(self, depth, rgb=None, scale=0.1):

        h, w = depth.shape

        vertices = []
        faces = []

        # vertices
        for y in range(h):
            for x in range(w):
                z = depth[y, x] * scale
                vertices.append([x, y, z])

        vertices = np.array(vertices)

        def idx(x, y):
            return y * w + x

        # faces (grid triangulation)
        for y in range(h - 1):
            for x in range(w - 1):

                i1 = idx(x, y)
                i2 = idx(x + 1, y)
                i3 = idx(x, y + 1)
                i4 = idx(x + 1, y + 1)

                faces.append([i1, i3, i2])
                faces.append([i2, i3, i4])

        faces = np.array(faces)

        mesh = trimesh.Trimesh(vertices=vertices, faces=faces)

        logger.info("Mesh généré ✔")

        return mesh

    def export_obj(self, mesh, path):
        mesh.export(path)
        logger.info(f"OBJ exporté: {path}")

    def export_glb(self, mesh, path):
        mesh.export(path)
        logger.info(f"GLB exporté: {path}")