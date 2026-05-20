import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:

    SECRET_KEY = os.getenv("SECRET_KEY")

    DB_PATH = os.path.join(BASE_DIR, "database.db")

    SQLALCHEMY_DATABASE_URI = "sqlite:///" + DB_PATH

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")