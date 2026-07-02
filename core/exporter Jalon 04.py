class OBJExporter:

    def export(self, path, vertices, faces):

        with open(path, "w") as f:

            # vertices
            for v in vertices:
                f.write(f"v {v[0]} {v[1]} {v[2]}\n")

            # faces (OBJ index commence à 1)
            for face in faces:
                f.write(f"f {face[0]+1} {face[1]+1} {face[2]+1}\n")