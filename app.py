# app.py
# Application Flask principale - Architecture professionnelle

from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
from config import config
import logging
from logging.handlers import RotatingFileHandler
import os

# Import des blueprints
from routes.web import web_bp, init_predictor as init_web_predictor
from routes.api import api_bp, init_predictor as init_api_predictor


def create_app(config_name='default'):
    """
    Factory pattern pour créer l'application Flask
    
    Args:
        config_name: Nom de la configuration à utiliser
    
    Returns:
        Application Flask configurée
    """
    app = Flask(__name__)
    
    # Charger la configuration
    app.config.from_object(config[config_name])
    
    # Configuration de CORS pour l'API
    CORS(app, resources={
        r"/api/*": {
            "origins": "*",
            "methods": ["GET", "POST", "OPTIONS"],
            "allow_headers": ["Content-Type"]
        }
    })
    
    # Configuration du logging
    setup_logging(app)
    
    # Enregistrer les blueprints
    app.register_blueprint(web_bp)
    app.register_blueprint(api_bp)
    
    # Route pour le favicon
    @app.route('/favicon.ico')
    def favicon():
        return app.send_static_file('favicon.ico')
    
    # Initialiser les prédicteurs
    init_web_predictor(app.config)
    init_api_predictor(app.config)
    
    # Gestionnaires d'erreurs globaux
    register_error_handlers(app)
    
    # Log du démarrage
    app.logger.info("Application démarrée avec succès")
    app.logger.info(f"Configuration: {config_name}")
    app.logger.info(f"Debug mode: {app.config.get('DEBUG')}")
    
    return app


def setup_logging(app):
    """Configure le système de logging"""
    
    # Créer le dossier logs s'il n'existe pas
    if not os.path.exists('logs'):
        os.makedirs('logs')
    
    # Configuration du handler de fichier avec rotation
    file_handler = RotatingFileHandler(
        'logs/precipitation_app.log',
        maxBytes=10240000,  # 10 MB
        backupCount=10
    )
    
    # Format des logs
    formatter = logging.Formatter(
        '[%(asctime)s] %(levelname)s in %(module)s: %(message)s'
    )
    file_handler.setFormatter(formatter)
    
    # Niveau de log selon le mode debug
    if app.config.get('DEBUG'):
        file_handler.setLevel(logging.DEBUG)
        app.logger.setLevel(logging.DEBUG)
    else:
        file_handler.setLevel(logging.INFO)
        app.logger.setLevel(logging.INFO)
    
    app.logger.addHandler(file_handler)
    
    # Log également dans la console
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    app.logger.addHandler(console_handler)


def register_error_handlers(app):
    """Enregistre les gestionnaires d'erreurs personnalisés"""
    
    @app.errorhandler(404)
    def not_found_error(error):
        if request_wants_json():
            return jsonify({'success': False, 'error': 'Ressource non trouvée'}), 404
        # Retourner une simple page HTML au lieu d'un template
        return '''
        <!DOCTYPE html>
        <html>
        <head><title>404 - Page non trouvée</title></head>
        <body style="font-family: Arial; text-align: center; padding: 50px;">
            <h1>404 - Page non trouvée</h1>
            <p><a href="/">Retour à l'accueil</a></p>
        </body>
        </html>
        ''', 404
    
    @app.errorhandler(500)
    def internal_error(error):
        app.logger.exception('Erreur interne du serveur')
        if request_wants_json():
            return jsonify({'success': False, 'error': 'Erreur interne du serveur'}), 500
        return '''
        <!DOCTYPE html>
        <html>
        <head><title>500 - Erreur serveur</title></head>
        <body style="font-family: Arial; text-align: center; padding: 50px;">
            <h1>500 - Erreur serveur</h1>
            <p><a href="/">Retour à l'accueil</a></p>
        </body>
        </html>
        ''', 500
    
    @app.errorhandler(Exception)
    def handle_exception(error):
        app.logger.exception('Exception non gérée')
        if request_wants_json():
            return jsonify({
                'success': False,
                'error': 'Une erreur inattendue s\'est produite'
            }), 500
        return '''
        <!DOCTYPE html>
        <html>
        <head><title>Erreur</title></head>
        <body style="font-family: Arial; text-align: center; padding: 50px;">
            <h1>Une erreur s'est produite</h1>
            <p><a href="/">Retour à l'accueil</a></p>
        </body>
        </html>
        ''', 500


def request_wants_json():
    """Détermine si la requête attend du JSON"""
    from flask import request
    best = request.accept_mimetypes.best_match(['application/json', 'text/html'])
    return best == 'application/json' and \
           request.accept_mimetypes[best] > request.accept_mimetypes['text/html']


# Point d'entrée de l'application
if __name__ == '__main__':
    # Déterminer l'environnement
    env = os.environ.get('FLASK_ENV', 'development')
    
    # Créer l'application
    app = create_app(env)
    
    # Récupérer la configuration
    host = app.config.get('HOST', '0.0.0.0')
    port = app.config.get('PORT', 5000)
    debug = app.config.get('DEBUG', True)
    
    # Démarrer le serveur
    print("=" * 60)
    print("🌧️  Système de Prédiction des Précipitations")
    print("=" * 60)
    print(f"📍 URL: http://{host}:{port}")
    print(f"🔧 Mode Debug: {debug}")
    print(f"📊 API disponible à: http://{host}:{port}/api/")
    print("=" * 60)
    print("Appuyez sur Ctrl+C pour arrêter le serveur")
    print("=" * 60)
    
    app.run(host=host, port=port, debug=debug)
