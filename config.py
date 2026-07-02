import os 
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))

load_dotenv(os.path.join(basedir, '.env'))

class Config:
        SECRET_KEY = os.environ.get('SECRET_KEY')
        if not SECRET_KEY:
                raise ValueError("NO SE ENCONTRO LA CLAVE")
        SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
        if not SQLALCHEMY_DATABASE_URI:
                raise ValueError("NO SE ENCONTRO DATABSE_URL")
        
        SQLALCHEMY_TRACK_MODIFICATIONS = False

        UPLOAD_FOLDER = os.path.join(basedir, 'app', 'static', 'uploads')
        MAX_CONTENT_LENGTH = 5 * 1024 * 1024
