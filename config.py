# config.py
# Configuration centralisée de l'application

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration de base pour l'application"""
    
    # Configuration Flask
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = os.environ.get('DEBUG', 'True').lower() == 'true'
    HOST = os.environ.get('HOST', '0.0.0.0')
    PORT = int(os.environ.get('PORT', 5000))
    
    # Configuration du système flou
    TEMP_MIN = 0
    TEMP_MAX = 40
    PRESSION_MIN = 950
    PRESSION_MAX = 1050
    HUMIDITE_MIN = 0
    HUMIDITE_MAX = 100
    PRECIPITATION_MIN = 0
    PRECIPITATION_MAX = 100
    
    # Seuils pour les catégories
    TEMP_BASSE = [0, 0, 15]
    TEMP_MOYENNE = [10, 20, 30]
    TEMP_HAUTE = [25, 40, 40]
    
    PRESSION_BASSE = [950, 950, 1000]
    PRESSION_MOYENNE = [980, 1010, 1030]
    PRESSION_HAUTE = [1020, 1050, 1050]
    
    HUMIDITE_FAIBLE = [0, 0, 40]
    HUMIDITE_MOYENNE = [30, 50, 70]
    HUMIDITE_ELEVEE = [60, 100, 100]
    
    PRECIP_FAIBLE = [0, 0, 40]
    PRECIP_MOYENNE = [30, 50, 70]
    PRECIP_ELEVEE = [60, 100, 100]


class DevelopmentConfig(Config):
    """Configuration pour le développement"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Configuration pour la production"""
    DEBUG = False
    TESTING = False


# Dictionnaire de configuration
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
