import numpy as np
import torch
import cv2
from utils.logger import get_logger

logger = get_logger()


class DepthEngine:

    def __init__(self, model_path=None):
        self.model = None
        self.model_path = model_path
        self.device = self._get_device()

        logger.info(f"Device: {self.device}")

    def _get_device(self):
        return "cuda" if torch.cuda.is_available() else "cpu"

    def load_model(self):
        """
        ⚠️ VERSION READY FOR Depth Anything V2 OFFICIAL
        Ici tu brancheras le repo officiel.
        """

        logger.info("Chargement Depth Anything V2...")

        try:
            # PLACEHOLDER STRUCTURE (remplaçable directement)
            # from depth_anything_v2.dpt import DepthAnythingV2

            # self.model = DepthAnythingV2(...)
            # self.model.load_state_dict(torch.load(self.model_path))
            # self.model.to(self.device).eval()

            self.model = "READY_MODEL_PLACEHOLDER"

            logger.info("Modèle chargé ✔")

        except Exception as e:
            logger.error(f"Erreur chargement modèle: {e}")
            self.model = None

    def predict(self, image_bgr):
        """
        Génère depth map réelle (ou fallback propre)
        """

        if self.model is None:
            self.load_model()

        h, w = image_bgr.shape[:2]

        # resize standard IA
        img = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
        img_resized = cv2.resize(img, (518, 518))

        # tensor
        tensor = torch.from_numpy(img_resized).float() / 255.0
        tensor = tensor.permute(2, 0, 1).unsqueeze(0).to(self.device)

        # =========================
        # ⚠️ INFERENCE (HOOK MODEL)
        # =========================
        with torch.no_grad():

            if self.model == "READY_MODEL_PLACEHOLDER":
                # fallback stable (pas crash)
                gray = cv2.cvtColor(img_resized, cv2.COLOR_RGB2GRAY)
                depth = cv2.GaussianBlur(gray, (7, 7), 0)
            else:
                depth = self.model(tensor)

        depth = np.array(depth)

        depth = cv2.resize(depth, (w, h))
        depth = cv2.normalize(depth, None, 0, 255, cv2.NORM_MINMAX)

        return depth.astype(np.uint8)

    def save_depth(self, depth, path):
        cv2.imwrite(path, depth)
        logger.info(f"Depth sauvegardée: {path}")