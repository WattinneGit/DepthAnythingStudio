from PIL import Image


class ImageController:

    def load_image(self, path: str):
        """
        Charge une image depuis le disque
        """
        image = Image.open(path)
        return image