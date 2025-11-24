# models/fuzzy_system.py
# Moteur de logique floue pour la prédiction des précipitations

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
from typing import Dict, Tuple, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FuzzyPrecipitationPredictor:
    """
    Système expert basé sur la logique floue pour prédire les précipitations.
    
    Utilise trois variables d'entrée (température, pression, humidité) et
    produit une prédiction de niveau de précipitation.
    """
    
    def __init__(self, config=None):
        """
        Initialise le système de logique floue.
        
        Args:
            config: Objet de configuration (optionnel)
        """
        self.config = config
        self._setup_fuzzy_variables()
        self._setup_membership_functions()
        self._setup_fuzzy_rules()
        self._create_control_system()
        logger.info("Système de logique floue initialisé avec succès")
    
    def _setup_fuzzy_variables(self):
        """Définit les variables floues (antécédents et conséquents)"""
        self.temperature = ctrl.Antecedent(np.arange(0, 41, 0.5), 'temperature')
        self.pression = ctrl.Antecedent(np.arange(950, 1051, 0.5), 'pression')
        self.humidite = ctrl.Antecedent(np.arange(0, 101, 0.5), 'humidite')
        self.precipitation = ctrl.Consequent(np.arange(0, 101, 0.5), 'precipitation')
        
        # Labels pour une meilleure lisibilité
        self.temperature.label = 'Température (°C)'
        self.pression.label = 'Pression (hPa)'
        self.humidite.label = 'Humidité (%)'
        self.precipitation.label = 'Précipitation (%)'
    
    def _setup_membership_functions(self):
        """Définit les fonctions d'appartenance pour chaque variable"""
        
        # Température - 3 ensembles flous
        self.temperature['basse'] = fuzz.trapmf(self.temperature.universe, [0, 0, 10, 15])
        self.temperature['moyenne'] = fuzz.trimf(self.temperature.universe, [10, 20, 30])
        self.temperature['haute'] = fuzz.trapmf(self.temperature.universe, [25, 30, 40, 40])
        
        # Pression atmosphérique - 3 ensembles flous
        self.pression['basse'] = fuzz.trapmf(self.pression.universe, [950, 950, 990, 1005])
        self.pression['moyenne'] = fuzz.trimf(self.pression.universe, [995, 1013, 1025])
        self.pression['haute'] = fuzz.trapmf(self.pression.universe, [1020, 1030, 1050, 1050])
        
        # Humidité - 3 ensembles flous
        self.humidite['faible'] = fuzz.trapmf(self.humidite.universe, [0, 0, 30, 45])
        self.humidite['moyenne'] = fuzz.trimf(self.humidite.universe, [35, 55, 75])
        self.humidite['elevee'] = fuzz.trapmf(self.humidite.universe, [65, 80, 100, 100])
        
        # Précipitation - 3 ensembles flous
        self.precipitation['faible'] = fuzz.trapmf(self.precipitation.universe, [0, 0, 25, 40])
        self.precipitation['moyenne'] = fuzz.trimf(self.precipitation.universe, [30, 50, 70])
        self.precipitation['elevee'] = fuzz.trapmf(self.precipitation.universe, [60, 75, 100, 100])
    
    def _setup_fuzzy_rules(self):
        """
        Définit les règles floues basées sur la connaissance météorologique.
        
        Règles basées sur les principes météorologiques :
        - Haute humidité + Basse pression = Forte probabilité de pluie
        - Faible humidité = Faible probabilité de pluie
        - etc.
        """
        self.rules = [
            # Règles principales pour précipitations élevées
            ctrl.Rule(self.humidite['elevee'] & self.pression['basse'], 
                     self.precipitation['elevee']),
            ctrl.Rule(self.humidite['elevee'] & self.pression['moyenne'] & self.temperature['basse'], 
                     self.precipitation['elevee']),
            ctrl.Rule(self.humidite['elevee'] & self.temperature['moyenne'] & self.pression['basse'], 
                     self.precipitation['elevee']),
            
            # Règles pour précipitations moyennes
            ctrl.Rule(self.humidite['moyenne'] & self.pression['basse'], 
                     self.precipitation['moyenne']),
            ctrl.Rule(self.humidite['elevee'] & self.pression['haute'], 
                     self.precipitation['moyenne']),
            ctrl.Rule(self.humidite['moyenne'] & self.pression['moyenne'] & self.temperature['basse'], 
                     self.precipitation['moyenne']),
            ctrl.Rule(self.temperature['haute'] & self.humidite['moyenne'] & self.pression['moyenne'], 
                     self.precipitation['moyenne']),
            
            # Règles pour précipitations faibles
            ctrl.Rule(self.humidite['faible'], 
                     self.precipitation['faible']),
            ctrl.Rule(self.pression['haute'] & self.humidite['moyenne'], 
                     self.precipitation['faible']),
            ctrl.Rule(self.pression['haute'] & self.humidite['faible'], 
                     self.precipitation['faible']),
            ctrl.Rule(self.temperature['haute'] & self.humidite['faible'], 
                     self.precipitation['faible']),
        ]
        
        logger.info(f"{len(self.rules)} règles floues configurées")
    
    def _create_control_system(self):
        """Crée le système de contrôle et la simulation"""
        # Ne pas créer le système ici, il sera créé à chaque prédiction
        pass
    
    def predict(self, temperature: float, pression: float, humidite: float) -> Dict:
        """
        Effectue une prédiction de précipitation.
        
        Args:
            temperature: Température en °C (0-40)
            pression: Pression atmosphérique en hPa (950-1050)
            humidite: Humidité relative en % (0-100)
        
        Returns:
            Dict contenant la prédiction et les détails
        """
        try:
            # Validation des entrées
            self._validate_inputs(temperature, pression, humidite)
            
            logger.info(f"Prédiction avec: temp={temperature}, press={pression}, hum={humidite}")
            
            # Créer de nouvelles variables pour chaque prédiction
            temp_var = ctrl.Antecedent(np.arange(0, 41, 0.5), 'temperature')
            press_var = ctrl.Antecedent(np.arange(950, 1051, 0.5), 'pression')
            hum_var = ctrl.Antecedent(np.arange(0, 101, 0.5), 'humidite')
            precip_var = ctrl.Consequent(np.arange(0, 101, 0.5), 'precipitation')
            
            # Définir les fonctions d'appartenance
            temp_var['basse'] = fuzz.trapmf(temp_var.universe, [0, 0, 10, 15])
            temp_var['moyenne'] = fuzz.trimf(temp_var.universe, [10, 20, 30])
            temp_var['haute'] = fuzz.trapmf(temp_var.universe, [25, 30, 40, 40])
            
            press_var['basse'] = fuzz.trapmf(press_var.universe, [950, 950, 990, 1005])
            press_var['moyenne'] = fuzz.trimf(press_var.universe, [995, 1013, 1025])
            press_var['haute'] = fuzz.trapmf(press_var.universe, [1020, 1030, 1050, 1050])
            
            hum_var['faible'] = fuzz.trapmf(hum_var.universe, [0, 0, 30, 45])
            hum_var['moyenne'] = fuzz.trimf(hum_var.universe, [35, 55, 75])
            hum_var['elevee'] = fuzz.trapmf(hum_var.universe, [65, 80, 100, 100])
            
            precip_var['faible'] = fuzz.trapmf(precip_var.universe, [0, 0, 25, 40])
            precip_var['moyenne'] = fuzz.trimf(precip_var.universe, [30, 50, 70])
            precip_var['elevee'] = fuzz.trapmf(precip_var.universe, [60, 75, 100, 100])
            
            # Définir la méthode de défuzzification pour la sortie
            precip_var.defuzzify_method = 'centroid'
            
            # Créer les règles avec les nouvelles variables
            # Règles plus robustes qui s'activent plus facilement
            rules = [
                # Règles pour précipitations élevées
                ctrl.Rule(hum_var['elevee'] & press_var['basse'], precip_var['elevee']),
                ctrl.Rule(hum_var['elevee'] & press_var['moyenne'], precip_var['elevee']),
                
                # Règles pour précipitations moyennes
                ctrl.Rule(hum_var['moyenne'] & press_var['basse'], precip_var['moyenne']),
                ctrl.Rule(hum_var['elevee'] & press_var['haute'], precip_var['moyenne']),
                ctrl.Rule(hum_var['moyenne'] & press_var['moyenne'], precip_var['moyenne']),
                ctrl.Rule(temp_var['haute'] & hum_var['moyenne'], precip_var['moyenne']),
                
                # Règles pour précipitations faibles
                ctrl.Rule(hum_var['faible'], precip_var['faible']),
                ctrl.Rule(press_var['haute'] & hum_var['moyenne'], precip_var['faible']),
                ctrl.Rule(press_var['haute'] & hum_var['faible'], precip_var['faible']),
                ctrl.Rule(temp_var['haute'] & hum_var['faible'], precip_var['faible']),
                
                # Règles par défaut pour couvrir tous les cas
                ctrl.Rule(temp_var['basse'] | temp_var['moyenne'] | temp_var['haute'], precip_var['moyenne']),
            ]
            
            # Créer le système de contrôle et la simulation
            control_system = ctrl.ControlSystem(rules)
            simulation = ctrl.ControlSystemSimulation(control_system)
            
            # Configuration des entrées
            simulation.input['temperature'] = temperature
            simulation.input['pression'] = pression
            simulation.input['humidite'] = humidite
            
            # Calcul de la prédiction
            try:
                simulation.compute()
            except Exception as compute_error:
                logger.error(f"Erreur lors de compute(): {compute_error}")
                raise
            
            # Vérifier si la sortie existe
            if 'precipitation' not in simulation.output:
                logger.error(f"Aucune sortie 'precipitation' générée. Outputs disponibles: {list(simulation.output.keys())}")
                raise ValueError("Le système flou n'a pas pu générer de prédiction. Aucune règle ne s'est activée.")
            
            # Récupération du résultat
            precipitation_value = simulation.output['precipitation']
            category = self._categorize_precipitation(precipitation_value)
            justification = self._generate_justification(
                temperature, pression, humidite, precipitation_value, category
            )
            
            # Calcul des degrés d'appartenance
            memberships = self._calculate_memberships(temperature, pression, humidite)
            
            result = {
                'success': True,
                'precipitation_value': round(precipitation_value, 2),
                'precipitation_category': category,
                'justification': justification,
                'inputs': {
                    'temperature': temperature,
                    'pression': pression,
                    'humidite': humidite
                },
                'memberships': memberships
            }
            
            logger.info(f"Prédiction réussie: {precipitation_value:.2f}% ({category})")
            return result
            
        except Exception as e:
            import traceback
            logger.error(f"Erreur lors de la prédiction: {str(e)}")
            logger.error(f"Traceback complet: {traceback.format_exc()}")
            return {
                'success': False,
                'error': str(e),
                'precipitation_value': None,
                'precipitation_category': None
            }
    
    def _validate_inputs(self, temperature: float, pression: float, humidite: float):
        """Valide les valeurs d'entrée"""
        if not (0 <= temperature <= 40):
            raise ValueError(f"Température hors limites: {temperature}°C (attendu: 0-40°C)")
        if not (950 <= pression <= 1050):
            raise ValueError(f"Pression hors limites: {pression} hPa (attendu: 950-1050 hPa)")
        if not (0 <= humidite <= 100):
            raise ValueError(f"Humidité hors limites: {humidite}% (attendu: 0-100%)")
    
    def _categorize_precipitation(self, value: float) -> str:
        """Catégorise le niveau de précipitation"""
        if value < 35:
            return "Faible"
        elif value < 65:
            return "Moyenne"
        else:
            return "Élevée"
    
    def _calculate_memberships(self, temp: float, press: float, hum: float) -> Dict:
        """Calcule les degrés d'appartenance pour chaque ensemble flou"""
        return {
            'temperature': {
                'basse': float(fuzz.interp_membership(self.temperature.universe, 
                                                       self.temperature['basse'].mf, temp)),
                'moyenne': float(fuzz.interp_membership(self.temperature.universe, 
                                                         self.temperature['moyenne'].mf, temp)),
                'haute': float(fuzz.interp_membership(self.temperature.universe, 
                                                       self.temperature['haute'].mf, temp))
            },
            'pression': {
                'basse': float(fuzz.interp_membership(self.pression.universe, 
                                                       self.pression['basse'].mf, press)),
                'moyenne': float(fuzz.interp_membership(self.pression.universe, 
                                                         self.pression['moyenne'].mf, press)),
                'haute': float(fuzz.interp_membership(self.pression.universe, 
                                                       self.pression['haute'].mf, press))
            },
            'humidite': {
                'faible': float(fuzz.interp_membership(self.humidite.universe, 
                                                        self.humidite['faible'].mf, hum)),
                'moyenne': float(fuzz.interp_membership(self.humidite.universe, 
                                                         self.humidite['moyenne'].mf, hum)),
                'elevee': float(fuzz.interp_membership(self.humidite.universe, 
                                                        self.humidite['elevee'].mf, hum))
            }
        }
    
    def _generate_justification(self, temp: float, press: float, hum: float, 
                               precip: float, category: str) -> str:
        """Génère une explication détaillée de la prédiction"""
        
        explanations = []
        
        # Analyse de l'humidité
        if hum >= 80:
            explanations.append(f"L'humidité est très élevée ({hum}%), ce qui favorise les précipitations.")
        elif hum >= 65:
            explanations.append(f"L'humidité est élevée ({hum}%), ce qui indique des conditions propices à la pluie.")
        elif hum <= 40:
            explanations.append(f"L'humidité est faible ({hum}%), ce qui réduit la probabilité de pluie.")
        
        # Analyse de la pression
        if press < 1000:
            explanations.append(f"La pression atmosphérique est basse ({press} hPa), signe d'un système dépressionnaire.")
        elif press > 1025:
            explanations.append(f"La pression atmosphérique est élevée ({press} hPa), associée à un temps stable.")
        
        # Analyse de la température
        if temp < 10:
            explanations.append(f"La température est basse ({temp}°C), les précipitations pourraient être sous forme de pluie froide ou neige.")
        elif temp > 30:
            explanations.append(f"La température est élevée ({temp}°C), ce qui peut générer des orages en présence d'humidité.")
        
        # Synthèse
        if category == "Élevée":
            explanations.append(f"➔ Conclusion : Forte probabilité de précipitations ({precip:.1f}%).")
        elif category == "Moyenne":
            explanations.append(f"➔ Conclusion : Probabilité modérée de précipitations ({precip:.1f}%).")
        else:
            explanations.append(f"➔ Conclusion : Faible probabilité de précipitations ({precip:.1f}%).")
        
        return " ".join(explanations)
    
    def visualize_memberships(self):
        """Génère des visualisations des fonctions d'appartenance"""
        import matplotlib.pyplot as plt
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Température
        self.temperature.view(ax=axes[0, 0])
        axes[0, 0].set_title('Fonctions d\'appartenance - Température')
        
        # Pression
        self.pression.view(ax=axes[0, 1])
        axes[0, 1].set_title('Fonctions d\'appartenance - Pression')
        
        # Humidité
        self.humidite.view(ax=axes[1, 0])
        axes[1, 0].set_title('Fonctions d\'appartenance - Humidité')
        
        # Précipitation
        self.precipitation.view(ax=axes[1, 1])
        axes[1, 1].set_title('Fonctions d\'appartenance - Précipitation')
        
        plt.tight_layout()
        return fig
