from ui.main_window import MainWindow
from models.project import Project
from core.pipeline import Pipeline


class Application:

    def __init__(self):

        self.project = Project()

        self.pipeline = Pipeline(self.project)

        self.window = MainWindow(self.project, self.pipeline)

    def run(self):
        self.window.mainloop()