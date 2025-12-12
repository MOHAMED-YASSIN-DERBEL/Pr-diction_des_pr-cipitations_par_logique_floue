# routes/api.py
# Routes API pour l'application de prédiction du rendement agricole

from flask import Blueprint, request, jsonify
from models.fuzzy_system import FuzzyAgriculturalYieldPredictor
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
    predictor = FuzzyAgriculturalYieldPredictor(config)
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


def validate_agricultural_data(data):
    """
    Valide les données agricoles
    
    Args:
        data: Dictionnaire avec les données
    
    Returns:
        tuple: (is_valid, error_message, validated_data)
    """
    required_fields = ['humidite_sol', 'temperature', 'precipitations', 'qualite_sol']
    
    # Vérifier la présence des champs requis
    for field in required_fields:
        if field not in data:
            return False, f"Le champ '{field}' est requis", None
    
    # Valider et convertir les valeurs
    try:
        humidite_sol = float(data['humidite_sol'])
        temperature = float(data['temperature'])
        precipitations = float(data['precipitations'])
        qualite_sol = float(data['qualite_sol'])
    except (ValueError, TypeError):
        return False, "Les valeurs doivent être des nombres", None
    
    # Valider les plages
    if not (0 <= humidite_sol <= 100):
        return False, "L'humidité du sol doit être entre 0 et 100%", None
    
    if not (0 <= temperature <= 45):
        return False, "La température doit être entre 0 et 45°C", None
    
    if not (0 <= precipitations <= 500):
        return False, "Les précipitations doivent être entre 0 et 500mm", None
    
    if not (0 <= qualite_sol <= 100):
        return False, "La qualité du sol doit être entre 0 et 100", None
    
    return True, None, {
        'humidite_sol': humidite_sol,
        'temperature': temperature,
        'precipitations': precipitations,
        'qualite_sol': qualite_sol
    }


@api_bp.route('/health', methods=['GET'])
def health_check():
    """Endpoint de vérification de santé"""
    return jsonify({
        'success': True,
        'status': 'healthy',
        'service': 'Agricultural Yield Prediction API',
        'version': '1.0.0'
    })


@api_bp.route('/predict', methods=['POST'])
@validate_json
def predict():
    """
    Endpoint principal de prédiction
    
    Body JSON:
    {
        "humidite_sol": 50.0,
        "temperature": 22.0,
        "precipitations": 200.0,
        "qualite_sol": 60.0
    }
    
    Response:
    {
        "success": true,
        "rendement_value": 65.5,
        "rendement_tonnes_hectare": 7.86,
        "rendement_category": "Moyen",
        "justification": "...",
        "inputs": {...},
        "memberships": {...}
    }
    """
    try:
        data = request.get_json()
        
        # Valider les données
        is_valid, error_message, validated_data = validate_agricultural_data(data)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': error_message
            }), 400
        
        # Effectuer la prédiction
        result = predictor.predict(
            validated_data['humidite_sol'],
            validated_data['temperature'],
            validated_data['precipitations'],
            validated_data['qualite_sol']
        )
        
        if result['success']:
            logger.info(f"Prédiction réussie: {result['rendement_value']}%")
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
            {"humidite_sol": 50, "temperature": 22, "precipitations": 200, "qualite_sol": 60},
            {"humidite_sol": 30, "temperature": 15, "precipitations": 100, "qualite_sol": 80}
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
            is_valid, error_message, validated_data = validate_agricultural_data(pred_data)
            
            if not is_valid:
                errors.append({
                    'index': idx,
                    'error': error_message,
                    'data': pred_data
                })
                continue
            
            result = predictor.predict(
                validated_data['humidite_sol'],
                validated_data['temperature'],
                validated_data['precipitations'],
                validated_data['qualite_sol']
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
            'defuzzification': 'Centroid Method',
            'application': 'Agricultural Yield Prediction'
        },
        'inputs': {
            'humidite_sol': {
                'name': 'Humidité du Sol',
                'unit': '%',
                'range': [0, 100],
                'sets': ['faible', 'moyenne', 'elevee']
            },
            'temperature': {
                'name': 'Température Moyenne',
                'unit': '°C',
                'range': [0, 45],
                'sets': ['froide', 'optimale', 'chaude']
            },
            'precipitations': {
                'name': 'Précipitations',
                'unit': 'mm',
                'range': [0, 500],
                'sets': ['insuffisantes', 'adequates', 'excessives']
            },
            'qualite_sol': {
                'name': 'Qualité du Sol',
                'unit': 'indice',
                'range': [0, 100],
                'sets': ['pauvre', 'moyenne', 'riche']
            }
        },
        'output': {
            'rendement': {
                'name': 'Rendement Agricole',
                'unit': 't/ha',
                'range': [0, 12],
                'sets': ['faible', 'moyen', 'eleve']
            }
        },
        'rules_count': 18,
        'categories': {
            'faible': {'range': [0, 35], 'description': 'Rendement insuffisant'},
            'moyen': {'range': [35, 65], 'description': 'Rendement acceptable'},
            'eleve': {'range': [65, 100], 'description': 'Excellent rendement'}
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
