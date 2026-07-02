import tkinter as tk

class MainWindow(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("DepthAnythingStudio v1.0-dev")
        self.geometry("1000x600")

        label = tk.Label(self, text="DepthAnythingStudio - Sprint 1")
        label.pack(pady=20)