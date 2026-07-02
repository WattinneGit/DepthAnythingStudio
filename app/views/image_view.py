import customtkinter as ctk
from PIL import Image
import numpy as np


class ImageView(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master)

        self.label = ctk.CTkLabel(self, text="Image non chargée")
        self.label.pack(expand=True)

        self.image_label = None

    def display_image(self, pil_image: Image.Image):

        img = pil_image.copy()
        img.thumbnail((512, 512))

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