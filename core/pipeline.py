import logging
from core.depth_engine import DepthEngine
from models.depth_map import DepthMap
from core.mesh_generator import MeshGenerator
from models.project import Mesh


class Pipeline:

    def __init__(self, project):
        self.project = project
        self.depth_engine = DepthEngine()
        self.mesh_generator = MeshGenerator()

    def run(self):

        logging.info("Pipeline started")

        if not self.project.image:
            logging.warning("No image loaded")
            return

        depth = self.depth_engine.predict(self.project.image)
        self.project.depth = DepthMap(data=depth)

        vertices, faces = self.mesh_generator.generate(depth)

        self.project.mesh = Mesh(
            vertices=vertices,
            faces=faces
        )

        logging.info("Mesh stored in project")
        logging.info("Pipeline finished")
        
        if self.project.mesh:
            v = len(self.project.mesh.vertices)
            f = len(self.project.mesh.faces)
            logging.info(f"Mesh: {v} vertices, {f} faces")