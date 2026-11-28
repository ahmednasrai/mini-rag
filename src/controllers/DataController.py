from .BaseController import BaseController

class DataController(BaseController):

    def __init__(self):
        self.app_settings=get_settings()
    
