# routes/web.py
# Routes web pour l'interface utilisateur

from flask import Blueprint, render_template, request
from models.fuzzy_system import FuzzyPrecipitationPredictor
import logging

logger = logging.getLogger(__name__)

# Créer le blueprint
web_bp = Blueprint('web', __name__)

# Instance du prédicteur (sera initialisée au démarrage)
predictor = None


def init_predictor(config=None):
    """Initialise le prédicteur flou"""
    global predictor
    predictor = FuzzyPrecipitationPredictor(config)
    logger.info("Prédicteur Web initialisé")


@web_bp.route('/', methods=['GET', 'POST'])
def index():
    """Page d'accueil avec formulaire de prédiction"""
    prediction = None
    inputs = None
    error_message = None
    
    if request.method == 'POST':
        try:
            # Récupérer les données du formulaire
            temperature = float(request.form.get('temperature', 0))
            pression = float(request.form.get('pression', 0))
            humidite = float(request.form.get('humidite', 0))
            
            inputs = {
                'temperature': temperature,
                'pression': pression,
                'humidite': humidite
            }
            
            # Effectuer la prédiction
            prediction = predictor.predict(temperature, pression, humidite)
            
            if not prediction['success']:
                error_message = prediction.get('error', 'Erreur lors de la prédiction')
                logger.error(f"Erreur de prédiction: {error_message}")
            else:
                logger.info(f"Prédiction réussie: {prediction['precipitation_value']}%")
                
        except ValueError as e:
            error_message = "Veuillez entrer des valeurs numériques valides"
            logger.error(f"Erreur de validation: {e}")
        except Exception as e:
            error_message = f"Erreur inattendue: {str(e)}"
            logger.exception("Erreur inattendue lors de la prédiction web")
    
    return render_template(
        'index.html',
        prediction=prediction if prediction and prediction['success'] else None,
        inputs=inputs,
        error_message=error_message
    )


@web_bp.route('/about')
def about():
    """Page à propos du système"""
    return render_template('about.html')


@web_bp.route('/api-docs')
def api_docs():
    """Documentation de l'API"""
    return render_template('api_docs.html')
