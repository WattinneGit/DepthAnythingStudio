import numpy as np
import logging


class DepthEngine:

    def predict(self, image_data):

        logging.info("DepthEngine: generating fake depth map")

        width, height = image_data.image.size

        depth = np.random.rand(height, width).astype(np.float32)

        return depth