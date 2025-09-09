import os
from dotenv import load_dotenv

# Load the environmental variables
load_dotenv()

print(os.environ.get('DATABASE_URL'))

class Config:
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'SECRET_KEY'