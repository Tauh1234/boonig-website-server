import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = (
        os.getenv("MYSQL_PUBLIC_URL")
        .replace("mysql://", "mysql+pymysql://")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False