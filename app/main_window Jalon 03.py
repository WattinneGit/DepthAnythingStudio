import customtkinter as ctk
from tkinter import filedialog

from app.views.image_view import ImageView
from app.views.depth_view import DepthView
from app.controllers.image_controller import ImageController
from core.depth_engine import DepthEngine


class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("DepthAnythingStudio - Jalon 3")
        self.geometry("1200x700")

        self.controller = ImageController()
        self.depth_engine = DepthEngine()

        self.image = None

        self._build_ui()

    def _build_ui(self):

        # toolbar
        self.btn_load = ctk.CTkButton(self, text="Ouvrir Image", command=self.open_image)
        self.btn_load.pack(pady=5)

        self.btn_depth = ctk.CTkButton(self, text="Générer Depth", command=self.generate_depth)
        self.btn_depth.pack(pady=5)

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

        depth = self.depth_engine.predict(self.image)
        self.depth_view.display_depth(depth)


def run_app():
    app = MainWindow()
    app.mainloop()