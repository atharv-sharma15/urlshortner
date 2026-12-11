import os

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql+psycopg2://app:app@localhost:5432/shortener')
BASE_URL = os.getenv('BASE_URL', 'http://127.0.0.1:8000')
