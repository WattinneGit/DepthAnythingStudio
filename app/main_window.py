import customtkinter as ctk
from tkinter import filedialog

from app.views.image_view import ImageView
from app.views.depth_view import DepthView
from app.controllers.image_controller import ImageController

from core.depth_engine import DepthEngine
from core.mesh_generator import MeshGenerator
from core.exporter import OBJExporter


class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("DepthAnythingStudio - Jalon 4")
        self.geometry("1300x700")

        self.controller = ImageController()
        self.depth_engine = DepthEngine()
        self.mesh_generator = MeshGenerator()
        self.exporter = OBJExporter()

        self.image = None
        self.depth = None
        self.mesh = None

        self._build_ui()

    def _build_ui(self):

        # boutons
        self.btn_load = ctk.CTkButton(self, text="Ouvrir Image", command=self.open_image)
        self.btn_load.pack(pady=5)

        self.btn_depth = ctk.CTkButton(self, text="Générer Depth", command=self.generate_depth)
        self.btn_depth.pack(pady=5)

        self.btn_mesh = ctk.CTkButton(self, text="Générer Mesh", command=self.generate_mesh)
        self.btn_mesh.pack(pady=5)

        self.btn_export = ctk.CTkButton(self, text="Exporter OBJ", command=self.export_mesh)
        self.btn_export.pack(pady=5)

        # views
        self.image_view = ImageView(self)
        self.image_view.pack(side="left", expand=True, fill="both")

        self.depth_view = DepthView(self)
        self.depth_view.pack(side="right", expand=True, fill="both")

    def open_image(self):

        path = filedialog.askopenfilename(
            filetypes=[("Images", "*.png *.jpg *.jpeg *.webp")]
        )

        if not path:
            return

        self.image = self.controller.load_image(path)
        self.image_view.display_image(self.image)

    def generate_depth(self):

        if self.image is None:
            return

        self.depth = self.depth_engine.predict(self.image)
        self.depth_view.display_depth(self.depth)

    def generate_mesh(self):

        if self.depth is None:
            return

        vertices, faces, uvs = self.mesh_generator.generate(self.depth)
        self.mesh = (vertices, faces, uvs)

        print(f"[Mesh] vertices: {len(vertices)} faces: {len(faces)}")

    def export_mesh(self):

        if self.mesh is None:
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".obj",
            filetypes=[("OBJ file", "*.obj")]
        )

        if not path:
            return

        vertices, faces, uvs = self.mesh
        
        # texture = image originale
        texture = self.image

        # uvs récupérés depuis génération mesh
        _, _, uvs = self.mesh_generator.generate(self.depth)

        self.exporter.export(path, vertices, faces, uvs, texture)

        print(f"[Export] OBJ + texture saved to {path}")
        
def run_app():
    app = MainWindow()
    app.mainloop()
        