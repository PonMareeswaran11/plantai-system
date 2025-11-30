import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # MongoDB Configuration
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/plants_db')
    
    # File Upload Configuration
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    UPLOAD_EXTENSIONS = ['jpg', 'jpeg', 'png', 'webp']
    
    # Model Configuration
    MODEL_PATH = 'models/plant_classifier_efficientnet.pth'
    CLASS_NAMES = [
        'Bamboo', 'Curry_Leaf', 'Guava', 'Hibiscus', 'Jasmine', 'Lemon',
        'Mango', 'Mentha', 'Neem', 'Papaya', 'Pomegranate', 'Rose', 'Tulasi'
    ]
    
    # API Configuration
    API_TIMEOUT = 30  # seconds
    
    # Wikipedia Configuration
    WIKIPEDIA_BASE_URL = "https://en.wikipedia.org/wiki/"
    USER_AGENT = "PlantAI/1.0 (Educational Project)"

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
