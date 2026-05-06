import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "StagePlatform AI API"
    VERSION: str = "1.0.0"
    MODEL_PATH: str = "../models/model.pkl"
    VECTORIZER_PATH: str = "../models/vectorizer.pkl"

settings = Settings()