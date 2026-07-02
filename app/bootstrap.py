from core.logger import setup_logger
from app.application import Application

def run():
    setup_logger()

    app = Application()
    app.run()