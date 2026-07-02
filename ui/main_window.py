import tkinter as tk


class MainWindow(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("DepthAnythingStudio v1.0-dev")
        self.geometry("1200x700")

        self._build_layout()

    def _build_layout(self):

        # ===== TOP BAR =====
        self.top_bar = tk.Frame(self, height=40, bg="#2c2c2c")
        self.top_bar.pack(side="top", fill="x")

        tk.Label(self.top_bar, text="Toolbar", fg="white", bg="#2c2c2c").pack(pady=10)

        # ===== MAIN AREA =====
        self.main_area = tk.Frame(self)
        self.main_area.pack(expand=True, fill="both")

        # LEFT PANEL
        self.left_panel = tk.Frame(self.main_area, width=200, bg="#1e1e1e")
        self.left_panel.pack(side="left", fill="y")

        tk.Label(self.left_panel, text="Project", fg="white", bg="#1e1e1e").pack(pady=10)

        # CENTER VIEWPORT
        self.viewport = tk.Frame(self.main_area, bg="#111111")
        self.viewport.pack(side="left", expand=True, fill="both")

        tk.Label(self.viewport, text="Viewport (3D)", fg="white", bg="#111111").pack(pady=10)

        # RIGHT PANEL
        self.right_panel = tk.Frame(self.main_area, width=250, bg="#1e1e1e")
        self.right_panel.pack(side="right", fill="y")

        tk.Label(self.right_panel, text="Properties", fg="white", bg="#1e1e1e").pack(pady=10)

        # ===== BOTTOM CONSOLE =====
        self.console = tk.Text(self, height=8, bg="black", fg="lime")
        self.console.pack(side="bottom", fill="x")

        self.log("UI initialized")

    def log(self, message: str):
        self.console.insert("end", message + "\n")
        self.console.see("end")