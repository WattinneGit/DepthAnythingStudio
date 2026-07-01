import customtkinter as ctk
from tkinter import filedialog
from PIL import Image, ImageTk

import numpy as np
import cv2
import os
import cv2

from core.settings import APP_NAME, WINDOW_WIDTH, WINDOW_HEIGHT
from core.image_loader import load_image_cv, cv_to_pil
from core.depth_engine import DepthEngine
from utils.logger import get_logger
from core.mesh_generator import MeshGenerator
#import os

logger = get_logger()


class DepthAnythingStudioApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title(f"{APP_NAME} v0.3")
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self.current_image = None
        self.current_depth = None

        self.depth_engine = DepthEngine()
        self.mesh_engine = MeshGenerator()
        
        self._build_layout()
        
        logger.info("v0.3 démarrée")

    def _build_layout(self):

        # ===== MENU =====
        self.menu_frame = ctk.CTkFrame(self, height=40)
        self.menu_frame.pack(fill="x")

        ctk.CTkLabel(
            self.menu_frame,
            text="DepthAnythingStudio",
            font=("Arial", 16, "bold")
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            self.menu_frame,
            text="Ouvrir image",
            command=self.open_image
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            self.menu_frame,
            text="Run Depth",
            command=self.run_depth
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            self.menu_frame,
            text="Save Depth",
            command=self.save_depth
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            self.menu_frame,
            text="Generate 3D",
            command=self.generate_3d
        ).pack(side="right", padx=5)

        # ===== MAIN =====
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(fill="both", expand=True)

        self.main_frame.grid_columnconfigure(0, weight=2)
        self.main_frame.grid_columnconfigure(1, weight=3)
        self.main_frame.grid_columnconfigure(2, weight=2)

        # LEFT (image)
        self.left_panel = ctk.CTkFrame(self.main_frame)
        self.left_panel.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        ctk.CTkLabel(self.left_panel, text="Image RGB").pack(pady=10)

        self.image_label = ctk.CTkLabel(self.left_panel, text="No image")
        self.image_label.pack()

        # CENTER (depth)
        self.center_panel = ctk.CTkFrame(self.main_frame)
        self.center_panel.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

        ctk.CTkLabel(self.center_panel, text="Depth Map").pack(pady=10)

        self.depth_label = ctk.CTkLabel(self.center_panel, text="No depth")
        self.depth_label.pack()

        # RIGHT
        self.right_panel = ctk.CTkFrame(self.main_frame)
        self.right_panel.grid(row=0, column=2, sticky="nsew", padx=5, pady=5)

        ctk.CTkLabel(self.right_panel, text="Settings").pack(pady=10)

        # STATUS
        self.status = ctk.CTkLabel(self, text="Ready", anchor="w")
        self.status.pack(fill="x", side="bottom")

    # ======================
    # LOAD IMAGE
    # ======================
    def open_image(self):

        path = filedialog.askopenfilename(
            filetypes=[("Images", "*.png *.jpg *.jpeg *.webp")]
        )

        if not path:
            return

        self.current_image = load_image_cv(path)

        pil = cv_to_pil(self.current_image)
        pil.thumbnail((450, 450))

        self.img_tk = ImageTk.PhotoImage(pil)

        self.image_label.configure(image=self.img_tk, text="")

        self.status.configure(text="Image chargée ✔")

        logger.info("Image chargée")

    # ======================
    # DEPTH INFERENCE
    # ======================
    def run_depth(self):

        if self.current_image is None:
            self.status.configure(text="Aucune image")
            return

        depth = self.depth_engine.predict(self.current_image)

        self.current_depth = depth

        # convert display
        depth_color = cv2.applyColorMap(depth, cv2.COLORMAP_INFERNO)

        pil = cv_to_pil(depth_color)
        pil.thumbnail((450, 450))

        self.depth_tk = ImageTk.PhotoImage(pil)

        self.depth_label.configure(image=self.depth_tk, text="")

        self.status.configure(text="Depth générée ✔")

        logger.info("Depth computed")
        
    def save_depth(self):

        if self.current_depth is None:
            self.status.configure(text="Aucune depth")
            return

        os.makedirs("exports", exist_ok=True)

        path = "exports/depth.png"
        cv2.imwrite(path, self.current_depth)

        self.status.configure(text="Depth sauvegardée ✔")
        logger.info("Depth exportée") 

    def generate_3d(self):

        import os

        if self.current_depth is None:
            self.status.configure(text="Pas de depth")
            return

        os.makedirs("exports", exist_ok=True)

        mesh = self.mesh_engine.depth_to_mesh(self.current_depth)

        obj_path = "exports/model.obj"
        glb_path = "exports/model.glb"

        self.mesh_engine.export_obj(mesh, obj_path)
        self.mesh_engine.export_glb(mesh, glb_path)

        self.status.configure(text="Mesh 3D généré ✔")

        print("3D export terminé")
                
    