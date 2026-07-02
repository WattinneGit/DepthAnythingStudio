import os
from PIL import Image


class OBJExporter:

    def export(self, path, vertices, faces, uvs, texture_image):

        base = os.path.splitext(path)[0]

        obj_path = base + ".obj"
        mtl_path = base + ".mtl"
        tex_path = base + "_texture.png"

        # 🔹 sauvegarde texture
        texture_image.save(tex_path)

        # 🔹 OBJ
        with open(obj_path, "w") as f:

            f.write(f"mtllib {os.path.basename(mtl_path)}\n")
            f.write("usemtl material0\n")

            for v in vertices:
                f.write(f"v {v[0]} {v[1]} {v[2]}\n")

            for uv in uvs:
                f.write(f"vt {uv[0]} {uv[1]}\n")

            for face in faces:
                i1, i2, i3 = face
                f.write(
                    f"f {i1+1}/{i1+1} {i2+1}/{i2+1} {i3+1}/{i3+1}\n"
                )

        # 🔹 MTL
        with open(mtl_path, "w") as f:
            f.write("newmtl material0\n")
            f.write(f"map_Kd {os.path.basename(tex_path)}\n")