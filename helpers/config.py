import os
from dotenv import load_dotenv
load_dotenv(".env")

class Settings:
    APP_NAME: str = os.getenv("APP_NAME")
    APP_VERSION: str = os.getenv("APP_VERSION")