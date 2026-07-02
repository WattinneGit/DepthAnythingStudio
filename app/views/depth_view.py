import customtkinter as ctk
from PIL import Image
import numpy as np


class DepthView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.label = ctk.CTkLabel(self, text="Depth map non générée")
        self.label.pack(expand=True)

        self.image_label = None

    def display_depth(self, depth_array: np.ndarray):

        img = Image.fromarray(depth_array).convert("RGB")
        img = img.resize((512, 512))

        # ✅ CTkImage (fix warning + support HDPI)
        ctk_img = ctk.CTkImage(
            light_image=img,
            dark_image=img,
            size=(512, 512)
        )

        if self.image_label is None:
            self.image_label = ctk.CTkLabel(self, image=ctk_img, text="")
            self.image_label.image = ctk_img
            self.image_label.pack(expand=True)
        else:
            self.image_label.configure(image=ctk_img)
            self.image_label.image = ctk_img