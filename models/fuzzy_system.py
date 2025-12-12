# models/fuzzy_system.py
# Moteur de logique floue pour la prédiction du rendement agricole

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
from typing import Dict
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FuzzyAgriculturalYieldPredictor:
    """
    Système expert basé sur la logique floue pour prédire le rendement agricole.
    
    Utilise quatre variables d'entrée:
    - Humidité du sol (%)
    - Température moyenne (°C)
    - Précipitations (mm)
    - Qualité du sol (indice 0-100)
    
    Produit une prédiction du rendement agricole (tonnes/hectare).
    """
    
    def __init__(self, config=None):
        """
        Initialise le système de logique floue.
        
        Args:
            config: Objet de configuration (optionnel)
        """
        self.config = config
        logger.info("Système de prédiction du rendement agricole initialisé avec succès")
    
    def predict(self, humidite_sol: float, temperature: float, precipitations: float, qualite_sol: float) -> Dict:
        """
        Effectue une prédiction de rendement agricole.
        
        Args:
            humidite_sol: Humidité du sol en % (0-100)
            temperature: Température moyenne en °C (0-45)
            precipitations: Précipitations en mm (0-500)
            qualite_sol: Indice de qualité du sol (0-100)
        
        Returns:
            Dict contenant la prédiction et les détails
        """
        try:
            # Validation des entrées
            self._validate_inputs(humidite_sol, temperature, precipitations, qualite_sol)
            
            logger.info(f"Prédiction avec: hum_sol={humidite_sol}%, temp={temperature}°C, precip={precipitations}mm, qual_sol={qualite_sol}")
            
            # Créer de nouvelles variables pour chaque prédiction
            hum_sol_var = ctrl.Antecedent(np.arange(0, 101, 1), 'humidite_sol')
            temp_var = ctrl.Antecedent(np.arange(0, 46, 1), 'temperature')
            precip_var = ctrl.Antecedent(np.arange(0, 501, 1), 'precipitations')
            qual_sol_var = ctrl.Antecedent(np.arange(0, 101, 1), 'qualite_sol')
            rendement_var = ctrl.Consequent(np.arange(0, 101, 1), 'rendement')
            
            # Définir les fonctions d'appartenance pour l'humidité du sol
            hum_sol_var['faible'] = fuzz.trapmf(hum_sol_var.universe, [0, 0, 20, 35])
            hum_sol_var['moyenne'] = fuzz.trimf(hum_sol_var.universe, [25, 50, 75])
            hum_sol_var['elevee'] = fuzz.trapmf(hum_sol_var.universe, [65, 80, 100, 100])
            
            # Définir les fonctions d'appartenance pour la température
            temp_var['froide'] = fuzz.trapmf(temp_var.universe, [0, 0, 10, 15])
            temp_var['optimale'] = fuzz.trimf(temp_var.universe, [12, 22, 32])
            temp_var['chaude'] = fuzz.trapmf(temp_var.universe, [28, 35, 45, 45])
            
            # Définir les fonctions d'appartenance pour les précipitations
            precip_var['insuffisantes'] = fuzz.trapmf(precip_var.universe, [0, 0, 50, 100])
            precip_var['adequates'] = fuzz.trimf(precip_var.universe, [80, 200, 350])
            precip_var['excessives'] = fuzz.trapmf(precip_var.universe, [300, 400, 500, 500])
            
            # Définir les fonctions d'appartenance pour la qualité du sol
            qual_sol_var['pauvre'] = fuzz.trapmf(qual_sol_var.universe, [0, 0, 25, 40])
            qual_sol_var['moyenne'] = fuzz.trimf(qual_sol_var.universe, [30, 50, 70])
            qual_sol_var['riche'] = fuzz.trapmf(qual_sol_var.universe, [60, 80, 100, 100])
            
            # Définir les fonctions d'appartenance pour le rendement (sortie)
            rendement_var['faible'] = fuzz.trapmf(rendement_var.universe, [0, 0, 20, 35])
            rendement_var['moyen'] = fuzz.trimf(rendement_var.universe, [25, 50, 75])
            rendement_var['eleve'] = fuzz.trapmf(rendement_var.universe, [65, 85, 100, 100])
            
            # Définir la méthode de défuzzification
            rendement_var.defuzzify_method = 'centroid'
            
            # Créer les règles floues
            rules = [
                # Règles pour rendement élevé
                ctrl.Rule(hum_sol_var['moyenne'] & temp_var['optimale'] & precip_var['adequates'] & qual_sol_var['riche'], rendement_var['eleve']),
                ctrl.Rule(hum_sol_var['moyenne'] & temp_var['optimale'] & qual_sol_var['riche'], rendement_var['eleve']),
                ctrl.Rule(temp_var['optimale'] & precip_var['adequates'] & qual_sol_var['riche'], rendement_var['eleve']),
                ctrl.Rule(hum_sol_var['moyenne'] & temp_var['optimale'] & precip_var['adequates'], rendement_var['eleve']),
                
                # Règles pour rendement moyen
                ctrl.Rule(hum_sol_var['moyenne'] & temp_var['optimale'], rendement_var['moyen']),
                ctrl.Rule(temp_var['optimale'] & qual_sol_var['moyenne'], rendement_var['moyen']),
                ctrl.Rule(hum_sol_var['moyenne'] & qual_sol_var['moyenne'], rendement_var['moyen']),
                ctrl.Rule(precip_var['adequates'] & qual_sol_var['moyenne'], rendement_var['moyen']),
                ctrl.Rule(hum_sol_var['elevee'] & temp_var['optimale'], rendement_var['moyen']),
                ctrl.Rule(temp_var['froide'] & qual_sol_var['riche'], rendement_var['moyen']),
                ctrl.Rule(temp_var['chaude'] & hum_sol_var['elevee'], rendement_var['moyen']),
                
                # Règles pour rendement faible
                ctrl.Rule(hum_sol_var['faible'], rendement_var['faible']),
                ctrl.Rule(temp_var['froide'] & qual_sol_var['pauvre'], rendement_var['faible']),
                ctrl.Rule(temp_var['chaude'] & hum_sol_var['faible'], rendement_var['faible']),
                ctrl.Rule(precip_var['insuffisantes'] & qual_sol_var['pauvre'], rendement_var['faible']),
                ctrl.Rule(precip_var['excessives'] & qual_sol_var['pauvre'], rendement_var['faible']),
                ctrl.Rule(qual_sol_var['pauvre'] & hum_sol_var['faible'], rendement_var['faible']),
                
                # Règle par défaut pour couvrir tous les cas
                ctrl.Rule(temp_var['froide'] | temp_var['optimale'] | temp_var['chaude'], rendement_var['moyen']),
            ]
            
            # Créer le système de contrôle et la simulation
            control_system = ctrl.ControlSystem(rules)
            simulation = ctrl.ControlSystemSimulation(control_system)
            
            # Configuration des entrées
            simulation.input['humidite_sol'] = humidite_sol
            simulation.input['temperature'] = temperature
            simulation.input['precipitations'] = precipitations
            simulation.input['qualite_sol'] = qualite_sol
            
            # Calcul de la prédiction
            try:
                simulation.compute()
            except Exception as compute_error:
                logger.error(f"Erreur lors de compute(): {compute_error}")
                raise
            
            # Vérifier si la sortie existe
            if 'rendement' not in simulation.output:
                logger.error(f"Aucune sortie 'rendement' générée. Outputs disponibles: {list(simulation.output.keys())}")
                raise ValueError("Le système flou n'a pas pu générer de prédiction. Aucune règle ne s'est activée.")
            
            # Récupération du résultat
            rendement_value = simulation.output['rendement']
            category = self._categorize_yield(rendement_value)
            justification = self._generate_justification(
                humidite_sol, temperature, precipitations, qualite_sol, rendement_value, category
            )
            
            # Calcul des degrés d'appartenance
            memberships = self._calculate_memberships(humidite_sol, temperature, precipitations, qualite_sol)
            
            # Conversion en tonnes/hectare (estimation basée sur le pourcentage)
            # On considère un rendement max théorique de 12 tonnes/hectare
            rendement_tonnes = round((rendement_value / 100) * 12, 2)
            
            result = {
                'success': True,
                'rendement_value': round(rendement_value, 2),
                'rendement_tonnes_hectare': rendement_tonnes,
                'rendement_category': category,
                'justification': justification,
                'inputs': {
                    'humidite_sol': humidite_sol,
                    'temperature': temperature,
                    'precipitations': precipitations,
                    'qualite_sol': qualite_sol
                },
                'memberships': memberships
            }
            
            logger.info(f"Prédiction réussie: {rendement_value:.2f}% ({category}) - {rendement_tonnes} t/ha")
            return result
            
        except Exception as e:
            import traceback
            logger.error(f"Erreur lors de la prédiction: {str(e)}")
            logger.error(f"Traceback complet: {traceback.format_exc()}")
            return {
                'success': False,
                'error': str(e),
                'rendement_value': None,
                'rendement_category': None
            }
    
    def _validate_inputs(self, humidite_sol: float, temperature: float, precipitations: float, qualite_sol: float):
        """Valide les valeurs d'entrée"""
        if not (0 <= humidite_sol <= 100):
            raise ValueError(f"Humidité du sol hors limites: {humidite_sol}% (attendu: 0-100%)")
        if not (0 <= temperature <= 45):
            raise ValueError(f"Température hors limites: {temperature}°C (attendu: 0-45°C)")
        if not (0 <= precipitations <= 500):
            raise ValueError(f"Précipitations hors limites: {precipitations}mm (attendu: 0-500mm)")
        if not (0 <= qualite_sol <= 100):
            raise ValueError(f"Qualité du sol hors limites: {qualite_sol} (attendu: 0-100)")
    
    def _categorize_yield(self, value: float) -> str:
        """Catégorise le niveau de rendement"""
        if value < 35:
            return "Faible"
        elif value < 65:
            return "Moyen"
        else:
            return "Élevé"
    
    def _calculate_memberships(self, hum_sol: float, temp: float, precip: float, qual_sol: float) -> Dict:
        """Calcule les degrés d'appartenance pour chaque ensemble flou"""
        
        # Recréer les univers pour le calcul
        hum_sol_universe = np.arange(0, 101, 1)
        temp_universe = np.arange(0, 46, 1)
        precip_universe = np.arange(0, 501, 1)
        qual_sol_universe = np.arange(0, 101, 1)
        
        return {
            'humidite_sol': {
                'faible': float(fuzz.interp_membership(hum_sol_universe, 
                    fuzz.trapmf(hum_sol_universe, [0, 0, 20, 35]), hum_sol)),
                'moyenne': float(fuzz.interp_membership(hum_sol_universe, 
                    fuzz.trimf(hum_sol_universe, [25, 50, 75]), hum_sol)),
                'elevee': float(fuzz.interp_membership(hum_sol_universe, 
                    fuzz.trapmf(hum_sol_universe, [65, 80, 100, 100]), hum_sol))
            },
            'temperature': {
                'froide': float(fuzz.interp_membership(temp_universe, 
                    fuzz.trapmf(temp_universe, [0, 0, 10, 15]), temp)),
                'optimale': float(fuzz.interp_membership(temp_universe, 
                    fuzz.trimf(temp_universe, [12, 22, 32]), temp)),
                'chaude': float(fuzz.interp_membership(temp_universe, 
                    fuzz.trapmf(temp_universe, [28, 35, 45, 45]), temp))
            },
            'precipitations': {
                'insuffisantes': float(fuzz.interp_membership(precip_universe, 
                    fuzz.trapmf(precip_universe, [0, 0, 50, 100]), precip)),
                'adequates': float(fuzz.interp_membership(precip_universe, 
                    fuzz.trimf(precip_universe, [80, 200, 350]), precip)),
                'excessives': float(fuzz.interp_membership(precip_universe, 
                    fuzz.trapmf(precip_universe, [300, 400, 500, 500]), precip))
            },
            'qualite_sol': {
                'pauvre': float(fuzz.interp_membership(qual_sol_universe, 
                    fuzz.trapmf(qual_sol_universe, [0, 0, 25, 40]), qual_sol)),
                'moyenne': float(fuzz.interp_membership(qual_sol_universe, 
                    fuzz.trimf(qual_sol_universe, [30, 50, 70]), qual_sol)),
                'riche': float(fuzz.interp_membership(qual_sol_universe, 
                    fuzz.trapmf(qual_sol_universe, [60, 80, 100, 100]), qual_sol))
            }
        }
    
    def _generate_justification(self, hum_sol: float, temp: float, precip: float, 
                               qual_sol: float, rendement: float, category: str) -> str:
        """Génère une explication détaillée de la prédiction"""
        
        explanations = []
        
        # Analyse de l'humidité du sol
        if hum_sol >= 65:
            explanations.append(f"L'humidité du sol est élevée ({hum_sol}%), ce qui peut favoriser la croissance mais risque d'engorger les racines.")
        elif hum_sol <= 35:
            explanations.append(f"L'humidité du sol est faible ({hum_sol}%), ce qui limite l'absorption des nutriments par les plantes.")
        else:
            explanations.append(f"L'humidité du sol est optimale ({hum_sol}%), favorisant une bonne croissance des cultures.")
        
        # Analyse de la température
        if temp < 15:
            explanations.append(f"La température est basse ({temp}°C), ce qui ralentit la croissance des plantes.")
        elif temp > 32:
            explanations.append(f"La température est élevée ({temp}°C), ce qui peut causer un stress thermique aux cultures.")
        else:
            explanations.append(f"La température est dans la plage optimale ({temp}°C) pour la croissance végétale.")
        
        # Analyse des précipitations
        if precip < 100:
            explanations.append(f"Les précipitations sont insuffisantes ({precip}mm), nécessitant potentiellement une irrigation.")
        elif precip > 350:
            explanations.append(f"Les précipitations sont excessives ({precip}mm), risquant d'inonder les cultures ou de lessiver les nutriments.")
        else:
            explanations.append(f"Les précipitations sont adéquates ({precip}mm) pour le développement des cultures.")
        
        # Analyse de la qualité du sol
        if qual_sol < 40:
            explanations.append(f"La qualité du sol est pauvre (indice: {qual_sol}), limitant le potentiel de rendement.")
        elif qual_sol > 70:
            explanations.append(f"La qualité du sol est excellente (indice: {qual_sol}), offrant un bon potentiel nutritif.")
        else:
            explanations.append(f"La qualité du sol est moyenne (indice: {qual_sol}).")
        
        # Synthèse
        rendement_tonnes = round((rendement / 100) * 12, 2)
        if category == "Élevé":
            explanations.append(f"➔ Conclusion : Les conditions sont favorables pour un rendement élevé estimé à {rendement_tonnes} tonnes/hectare.")
        elif category == "Moyen":
            explanations.append(f"➔ Conclusion : Les conditions permettent un rendement moyen estimé à {rendement_tonnes} tonnes/hectare.")
        else:
            explanations.append(f"➔ Conclusion : Les conditions limitent le rendement à environ {rendement_tonnes} tonnes/hectare. Des améliorations sont recommandées.")
        
        return " ".join(explanations)
