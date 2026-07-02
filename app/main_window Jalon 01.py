import customtkinter as ctk
from tkinter import filedialog

from app.views.image_view import ImageView
from app.controllers.image_controller import ImageController

class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("DepthAnythingStudio 1.0 - Jalon 2")
        self.geometry("1100x700")

        self.controller = ImageController()

        self._build_ui()

    def _build_ui(self):

        # Toolbar simple
        self.btn = ctk.CTkButton(
            self,
            text="Ouvrir Image",
            command=self.open_image
        )
        self.btn.pack(pady=10)

        # Zone image
        self.image_view = ImageView(self)
        self.image_view.pack(expand=True, fill="both")

    def open_image(self):

        path = filedialog.askopenfilename(
            filetypes=[("Images", "*.png *.jpg *.jpeg *.webp")]
        )

        if not path:
            return

        image = self.controller.load_image(path)
        self.image_view.display_image(image)


def run_app():
    app = MainWindow()
    app.mainloop()