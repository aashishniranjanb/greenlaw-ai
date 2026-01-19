from dotenv import load_dotenv
import os

load_dotenv()

APP_NAME = "GreenLaw"
ENV = os.getenv("ENV", "development")
