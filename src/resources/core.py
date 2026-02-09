from resources.config import Config
from resources.translation import Translate
from utils.logger import setup_logger

logger = setup_logger(__name__)
config = None
translate = None


def init():
    global config, translate
    Config.load()
    config = Config.get()
    translate = Translate(language=config.language)
