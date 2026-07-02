import torch
import numpy as np
import cv2


class DepthEngine:

    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"[DepthEngine] Device: {self.device}")

        # ⚠️ Ici on simule le modèle pour Jalon 3 stable
        # On branchera Depth Anything V2 réel ensuite proprement

    def predict(self, pil_image):
        """
        Retourne une depth map normalisée (0-255)
        """

        image = np.array(pil_image)

        # BGR conversion
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        # Simulation depth (structure stable pour pipeline)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        depth = cv2.GaussianBlur(gray, (9, 9), 0)

        # normalisation
        depth = cv2.normalize(depth, None, 0, 255, cv2.NORM_MINMAX)

        return depth.astype(np.uint8)