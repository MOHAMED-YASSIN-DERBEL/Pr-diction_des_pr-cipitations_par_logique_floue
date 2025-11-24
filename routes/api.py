# routes/api.py
# Routes API pour l'application de prédiction météorologique

from flask import Blueprint, request, jsonify
from models.fuzzy_system import FuzzyPrecipitationPredictor
from functools import wraps
import logging

logger = logging.getLogger(__name__)

# Créer le blueprint
api_bp = Blueprint('api', __name__, url_prefix='/api')

# Instance du prédicteur (sera initialisée au démarrage)
predictor = None


def init_predictor(config=None):
    """Initialise le prédicteur flou"""
    global predictor
    predictor = FuzzyPrecipitationPredictor(config)
    logger.info("Prédicteur API initialisé")


def validate_json(f):
    """Décorateur pour valider la présence de JSON dans la requête"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not request.is_json:
            return jsonify({
                'success': False,
                'error': 'Content-Type doit être application/json'
            }), 400
        return f(*args, **kwargs)
    return decorated_function


def validate_weather_data(data):
    """
    Valide les données météorologiques
    
    Args:
        data: Dictionnaire avec les données
    
    Returns:
        tuple: (is_valid, error_message, validated_data)
    """
    required_fields = ['temperature', 'pression', 'humidite']
    
    # Vérifier la présence des champs requis
    for field in required_fields:
        if field not in data:
            return False, f"Le champ '{field}' est requis", None
    
    # Valider et convertir les valeurs
    try:
        temperature = float(data['temperature'])
        pression = float(data['pression'])
        humidite = float(data['humidite'])
    except (ValueError, TypeError):
        return False, "Les valeurs doivent être des nombres", None
    
    # Valider les plages
    if not (0 <= temperature <= 40):
        return False, "La température doit être entre 0 et 40°C", None
    
    if not (950 <= pression <= 1050):
        return False, "La pression doit être entre 950 et 1050 hPa", None
    
    if not (0 <= humidite <= 100):
        return False, "L'humidité doit être entre 0 et 100%", None
    
    return True, None, {
        'temperature': temperature,
        'pression': pression,
        'humidite': humidite
    }


@api_bp.route('/health', methods=['GET'])
def health_check():
    """Endpoint de vérification de santé"""
    return jsonify({
        'success': True,
        'status': 'healthy',
        'service': 'Precipitation Prediction API',
        'version': '1.0.0'
    })


@api_bp.route('/predict', methods=['POST'])
@validate_json
def predict():
    """
    Endpoint principal de prédiction
    
    Body JSON:
    {
        "temperature": 25.0,
        "pression": 1013.0,
        "humidite": 70.0
    }
    
    Response:
    {
        "success": true,
        "precipitation_value": 65.5,
        "precipitation_category": "Moyenne",
        "justification": "...",
        "inputs": {...},
        "memberships": {...}
    }
    """
    try:
        data = request.get_json()
        
        # Valider les données
        is_valid, error_message, validated_data = validate_weather_data(data)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': error_message
            }), 400
        
        # Effectuer la prédiction
        result = predictor.predict(
            validated_data['temperature'],
            validated_data['pression'],
            validated_data['humidite']
        )
        
        if result['success']:
            logger.info(f"Prédiction réussie: {result['precipitation_value']}%")
            return jsonify(result), 200
        else:
            logger.error(f"Erreur de prédiction: {result.get('error')}")
            return jsonify(result), 500
            
    except Exception as e:
        logger.exception("Erreur inattendue lors de la prédiction")
        return jsonify({
            'success': False,
            'error': f'Erreur serveur: {str(e)}'
        }), 500


@api_bp.route('/batch-predict', methods=['POST'])
@validate_json
def batch_predict():
    """
    Endpoint pour des prédictions en lot
    
    Body JSON:
    {
        "predictions": [
            {"temperature": 25, "pression": 1013, "humidite": 70},
            {"temperature": 15, "pression": 990, "humidite": 85}
        ]
    }
    """
    try:
        data = request.get_json()
        
        if 'predictions' not in data or not isinstance(data['predictions'], list):
            return jsonify({
                'success': False,
                'error': 'Le champ "predictions" doit être une liste'
            }), 400
        
        if len(data['predictions']) > 100:
            return jsonify({
                'success': False,
                'error': 'Maximum 100 prédictions par requête'
            }), 400
        
        results = []
        errors = []
        
        for idx, pred_data in enumerate(data['predictions']):
            is_valid, error_message, validated_data = validate_weather_data(pred_data)
            
            if not is_valid:
                errors.append({
                    'index': idx,
                    'error': error_message,
                    'data': pred_data
                })
                continue
            
            result = predictor.predict(
                validated_data['temperature'],
                validated_data['pression'],
                validated_data['humidite']
            )
            
            results.append({
                'index': idx,
                'result': result
            })
        
        return jsonify({
            'success': True,
            'total': len(data['predictions']),
            'successful': len(results),
            'failed': len(errors),
            'results': results,
            'errors': errors
        }), 200
        
    except Exception as e:
        logger.exception("Erreur lors du traitement par lot")
        return jsonify({
            'success': False,
            'error': f'Erreur serveur: {str(e)}'
        }), 500


@api_bp.route('/info', methods=['GET'])
def get_info():
    """Retourne des informations sur le système de logique floue"""
    return jsonify({
        'success': True,
        'system': {
            'type': 'Fuzzy Logic System',
            'algorithm': 'Mamdani Inference',
            'defuzzification': 'Centroid Method'
        },
        'inputs': {
            'temperature': {
                'name': 'Température',
                'unit': '°C',
                'range': [0, 40],
                'sets': ['basse', 'moyenne', 'haute']
            },
            'pression': {
                'name': 'Pression Atmosphérique',
                'unit': 'hPa',
                'range': [950, 1050],
                'sets': ['basse', 'moyenne', 'haute']
            },
            'humidite': {
                'name': 'Humidité Relative',
                'unit': '%',
                'range': [0, 100],
                'sets': ['faible', 'moyenne', 'elevee']
            }
        },
        'output': {
            'precipitation': {
                'name': 'Précipitation',
                'unit': '%',
                'range': [0, 100],
                'sets': ['faible', 'moyenne', 'elevee']
            }
        },
        'rules_count': 11,
        'categories': {
            'faible': {'range': [0, 35], 'description': 'Faible probabilité de pluie'},
            'moyenne': {'range': [35, 65], 'description': 'Probabilité modérée de pluie'},
            'elevee': {'range': [65, 100], 'description': 'Forte probabilité de pluie'}
        }
    })


@api_bp.errorhandler(404)
def not_found(error):
    """Gestionnaire d'erreur 404"""
    return jsonify({
        'success': False,
        'error': 'Endpoint non trouvé'
    }), 404


@api_bp.errorhandler(405)
def method_not_allowed(error):
    """Gestionnaire d'erreur 405"""
    return jsonify({
        'success': False,
        'error': 'Méthode HTTP non autorisée'
    }), 405


@api_bp.errorhandler(500)
def internal_error(error):
    """Gestionnaire d'erreur 500"""
    logger.exception("Erreur interne du serveur")
    return jsonify({
        'success': False,
        'error': 'Erreur interne du serveur'
    }), 500
