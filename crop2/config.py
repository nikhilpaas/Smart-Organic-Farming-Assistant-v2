import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'organic-farming-demo-key')
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    JSON_SORT_KEYS = False
