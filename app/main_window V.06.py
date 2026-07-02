import customtkinter as ctk


class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("DepthAnythingStudio 1.0 - Jalon 1")
        self.geometry("1000x600")

        label = ctk.CTkLabel(self, text="Projet OK ✔ Jalon 1")
        label.pack(pady=50)


def run_app():
    app = MainWindow()
    app.mainloop()