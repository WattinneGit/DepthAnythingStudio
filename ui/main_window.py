from tkinter import filedialog
from PIL import Image, ImageTk
from models.image_data import ImageData
import tkinter as tk
import numpy as np
from PIL import Image
from tkinter import filedialog
from exporters.obj_exporter import OBJExporter
from ui.viewport_3d import Viewport3D


class MainWindow(tk.Tk):

    def __init__(self, project, pipeline):
        super().__init__()

        self.project = project
        self.pipeline = pipeline

        self.title("DepthAnythingStudio v1.0-dev")
        self.geometry("1200x700")

        # IMPORTANT : on construit l'UI ici
        self._build_layout()

    def _build_layout(self):

        # ===== TOP BAR =====
        self.top_bar = tk.Frame(self, height=40, bg="#2c2c2c")
        self.top_bar.pack(side="top", fill="x")

        tk.Label(
            self.top_bar,
            text="DepthAnythingStudio - Toolbar",
            fg="white",
            bg="#2c2c2c"
        ).pack(pady=10)
        
        tk.Button(
            self.top_bar,
            text="Run Pipeline",
            command=self.run_pipeline
        ).pack(side="left", padx=10)

        tk.Button(
            self.top_bar,
            text="Load Image",
            command=self.load_image
        ).pack(side="left", padx=10)
        
        tk.Button(
            self.top_bar,
            text="Export OBJ",
            command=self.export_obj
        ).pack(side="left", padx=10)

        # ===== MAIN AREA =====
        self.main_area = tk.Frame(self)
        self.main_area.pack(expand=True, fill="both")

        # LEFT PANEL
        self.left_panel = tk.Frame(self.main_area, width=200, bg="#1e1e1e")
        self.left_panel.pack(side="left", fill="y")

        tk.Label(
            self.left_panel,
            text="Project",
            fg="white",
            bg="#1e1e1e"
        ).pack(pady=10)

        # CENTER VIEWPORT
        self.viewport = Viewport3D(self.main_area)
        self.viewport.pack(side="left", expand=True, fill="both")
        self.viewport.focus_set()

        tk.Label(
            self.viewport,
            text="Viewport (3D)",
            fg="white",
            bg="#111111"
        ).pack(pady=10)

        # RIGHT PANEL
        self.right_panel = tk.Frame(self.main_area, width=250, bg="#1e1e1e")
        self.right_panel.pack(side="right", fill="y")

        tk.Label(
            self.right_panel,
            text="Properties",
            fg="white",
            bg="#1e1e1e"
        ).pack(pady=10)

        # ===== CONSOLE =====
        self.console = tk.Text(self, height=8, bg="black", fg="lime")
        self.console.pack(side="bottom", fill="x")

        self.log("UI initialized successfully")

    def log(self, message: str):
        self.console.insert("end", message + "\n")
        self.console.see("end")
        
    def run_pipeline(self):

        self.log("Running pipeline...")

        self.pipeline.run()

        if self.project.depth is not None:
            self.log("Depth generated")

            self.show_depth(self.project.depth.data)
            
        if self.project.mesh:
            self.viewport.set_mesh(self.project.mesh)            

        self.log("Pipeline completed")       
            
            
    def load_image(self):

        file_path = filedialog.askopenfilename(
            filetypes=[("Images", "*.png *.jpg *.jpeg")]
        )

        if not file_path:
            return

        image = Image.open(file_path)

        # stockage dans project
        self.project.image = ImageData(
            path=file_path,
            image=image
        )

        self.log(f"Image loaded: {file_path}")

        self.show_image(image)          

    def show_image(self, image):

        # resize pour affichage
        img = image.copy()
        img.thumbnail((600, 400))

        self.tk_image = ImageTk.PhotoImage(img)

        if hasattr(self, "image_label"):
            self.image_label.destroy()

        self.image_label = tk.Label(self.viewport, image=self.tk_image)
        self.image_label.pack()        
        
    def show_depth(self, depth_array):

        # normalisation 0-255
        min_val = depth_array.min()
        range_val = np.ptp(depth_array)
        depth_norm = (depth_array - depth_array.min()) / (np.ptp(depth_array) + 1e-8)
        depth_img = (depth_norm * 255).astype(np.uint8)

        img = Image.fromarray(depth_img, mode="L")

        img.thumbnail((600, 400))

        from PIL import ImageTk
        self.tk_image = ImageTk.PhotoImage(img)

        if hasattr(self, "image_label"):
            self.image_label.destroy()

        self.image_label = tk.Label(self.viewport, image=self.tk_image)
        self.image_label.pack()        
        
        
    def export_obj(self):

        if not self.project.mesh:
            self.log("No mesh to export")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".obj",
            filetypes=[("OBJ files", "*.obj")]
        )

        if not file_path:
            return

        exporter = OBJExporter()

        exporter.export(
            file_path,
            self.project.mesh.vertices,
            self.project.mesh.faces
        )

        self.log(f"Exported OBJ: {file_path}")        