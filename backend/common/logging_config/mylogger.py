import logging.config
import json

from backend.common.config import BASE_DIR

def setup_logging():
    config_file = BASE_DIR / 'backend' / 'common' / 'logging_config' / 'config.json'
    with open(config_file) as file:
        config = json.load(file)
    logging.config.dictConfig(config)


