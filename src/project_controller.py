from ui.dialog import show_dialog
from utils.files import delete_files


class ProjectController:
    def __init__(self, gui, movie_info, on_quit=None, on_delete=None):
        self.on_delete = on_delete
        self.gui = gui
        self.movie_info = movie_info
        self.on_quit = on_quit

    def delete_project(self):
        self.gui.show_progressbar = False
        user_choice = show_dialog(self.gui.screen, "main_ui.delete_project_dialog",
                                  y=0.9)
        match user_choice:
            case "backspace":
                return
            case "return":
                delete_files()
            case "escape":
                if self.on_quit:
                    self.on_quit()
