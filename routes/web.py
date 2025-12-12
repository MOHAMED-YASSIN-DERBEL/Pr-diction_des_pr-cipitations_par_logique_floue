# routes/web.py
# Routes web pour l'interface utilisateur - Rendement Agricole

from flask import Blueprint, render_template, request
from models.fuzzy_system import FuzzyAgriculturalYieldPredictor
import logging

logger = logging.getLogger(__name__)

# Créer le blueprint
web_bp = Blueprint('web', __name__)

# Instance du prédicteur (sera initialisée au démarrage)
predictor = None


def init_predictor(config=None):
    """Initialise le prédicteur flou"""
    global predictor
    predictor = FuzzyAgriculturalYieldPredictor(config)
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
            humidite_sol = float(request.form.get('humidite_sol', 50))
            temperature = float(request.form.get('temperature', 22))
            precipitations = float(request.form.get('precipitations', 200))
            qualite_sol = float(request.form.get('qualite_sol', 60))
            
            inputs = {
                'humidite_sol': humidite_sol,
                'temperature': temperature,
                'precipitations': precipitations,
                'qualite_sol': qualite_sol
            }
            
            # Effectuer la prédiction
            prediction = predictor.predict(humidite_sol, temperature, precipitations, qualite_sol)
            
            if not prediction['success']:
                error_message = prediction.get('error', 'Erreur lors de la prédiction')
                logger.error(f"Erreur de prédiction: {error_message}")
            else:
                logger.info(f"Prédiction réussie: {prediction['rendement_value']}%")
                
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
