import os

class Config:
    SECRET_KEY = 'dev-secret-key'
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:Dheeraj%4022@localhost:5432/task_manager'
    SQLALCHEMY_TRACK_MODIFICATIONS = False