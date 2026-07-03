import logging


class OBJExporter:

    def export(self, path, vertices, faces):

        logging.info(f"Exporting OBJ to {path}")

        with open(path, "w") as f:

            f.write("# DepthAnythingStudio OBJ Export\n")

            # vertices
            for v in vertices:
                f.write(f"v {v[0]} {v[1]} {v[2]}\n")

            # faces (OBJ start at 1)
            for face in faces:
                f.write(f"f {face[0]+1} {face[1]+1} {face[2]+1}\n")

        logging.info("OBJ export completed")