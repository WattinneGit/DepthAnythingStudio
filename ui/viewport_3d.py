import tkinter as tk
import numpy as np


class Viewport3D(tk.Frame):

    def __init__(self, master):
        super().__init__(master, bg="#202020")

        self.mesh = None

        self.angle = 0
        self.zoom = 1.0

        self.canvas = tk.Canvas(
            self,
            bg="#202020",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<B1-Motion>", self.rotate)
        self.canvas.bind("<MouseWheel>", self.zoom_mouse)

    def set_mesh(self, mesh):
        self.mesh = mesh
        self.render()

    def rotate(self, event):
        self.angle += 2
        self.render()

    def zoom_mouse(self, event):

        if event.delta > 0:
            self.zoom *= 1.1
        else:
            self.zoom /= 1.1

        self.render()

    def render(self):

        self.canvas.delete("all")

        if self.mesh is None:
            return

        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()

        angle = np.radians(self.angle)

        cos_a = np.cos(angle)
        sin_a = np.sin(angle)

        scale = 8 * self.zoom

        for vertex in self.mesh.vertices[::20]:

            x = vertex[0]
            y = vertex[1]
            z = vertex[2]

            xr = x * cos_a - y * sin_a
            yr = x * sin_a + y * cos_a

            px = int(w / 2 + xr * scale)
            py = int(h / 2 - yr * scale)

            shade = int(np.clip((z + 1) * 127, 30, 255))

            color = f"#{shade:02x}{shade:02x}{shade:02x}"

            self.canvas.create_oval(
                px,
                py,
                px + 2,
                py + 2,
                fill=color,
                outline=""
            )