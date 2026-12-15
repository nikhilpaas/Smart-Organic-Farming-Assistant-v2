import json
import os
from config import Config


def load_data(filename):
    path = os.path.join(Config.DATA_DIR, filename)
    with open(path, 'r', encoding='utf-8') as file:
        return json.load(file)
