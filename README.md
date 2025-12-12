# 🌾 Système de Prédiction du Rendement Agricole par Logique Floue

Application web professionnelle utilisant la logique floue pour prédire le rendement agricole à partir de l'humidité du sol, la température, les précipitations et la qualité du sol.

## 📋 Aperçu du Projet

Ce système expert utilise **18 règles floues** pour analyser les conditions agricoles et fournir une prédiction fiable du rendement en tonnes par hectare. L'application propose à la fois une interface web interactive et une API REST complète.

### ✨ Fonctionnalités Principales

- 🎯 **Prédiction précise** basée sur la logique floue (Mamdani)
- 🎨 **Interface moderne** avec design responsive et thème sombre
- 📊 **Visualisation des degrés d'appartenance** pour chaque variable
- 🔍 **Justifications détaillées** des prédictions
- 🚀 **API REST complète** pour l'intégration
- 📱 **Compatible mobile** et tous navigateurs
- ⚡ **Performance optimisée** avec validation en temps réel

## 🧠 Variables du Système Flou

### Variables d'Entrée

| Variable | Plage | Ensembles Flous |
|----------|-------|-----------------|
| **Humidité du Sol** | 0-100% | Faible, Moyenne, Élevée |
| **Température** | 0-45°C | Froide, Optimale, Chaude |
| **Précipitations** | 0-500mm | Faibles, Modérées, Abondantes |
| **Qualité du Sol** | 0-100 | Pauvre, Moyenne, Riche |

### Variable de Sortie

| Variable | Plage | Ensembles Flous |
|----------|-------|-----------------|
| **Rendement** | 0-100% → 0-12 t/ha | Faible, Moyen, Élevé |

## 📜 Règles Floues (18 règles)

Le système utilise des règles expertes basées sur les connaissances agronomiques :

### 🌟 Règles pour Rendement Élevé (4 règles)

| # | Condition | Résultat |
|---|-----------|----------|
| 1 | Humidité moyenne **ET** Température optimale **ET** Précipitations adéquates **ET** Sol riche | ✅ Rendement élevé |
| 2 | Humidité moyenne **ET** Température optimale **ET** Sol riche | ✅ Rendement élevé |
| 3 | Température optimale **ET** Précipitations adéquates **ET** Sol riche | ✅ Rendement élevé |
| 4 | Humidité moyenne **ET** Température optimale **ET** Précipitations adéquates | ✅ Rendement élevé |

### 📊 Règles pour Rendement Moyen (8 règles)

| # | Condition | Résultat |
|---|-----------|----------|
| 5 | Humidité moyenne **ET** Température optimale | 📊 Rendement moyen |
| 6 | Température optimale **ET** Sol moyenne | 📊 Rendement moyen |
| 7 | Humidité moyenne **ET** Sol moyenne | 📊 Rendement moyen |
| 8 | Précipitations adéquates **ET** Sol moyenne | 📊 Rendement moyen |
| 9 | Humidité élevée **ET** Température optimale | 📊 Rendement moyen |
| 10 | Température froide **ET** Sol riche | 📊 Rendement moyen |
| 11 | Température chaude **ET** Humidité élevée | 📊 Rendement moyen |
| 12 | Température froide **OU** Température optimale **OU** Température chaude | 📊 Rendement moyen (règle par défaut) |

### ⚠️ Règles pour Rendement Faible (6 règles)

| # | Condition | Résultat |
|---|-----------|----------|
| 13 | Humidité faible | ⚠️ Rendement faible |
| 14 | Température froide **ET** Sol pauvre | ⚠️ Rendement faible |
| 15 | Température chaude **ET** Humidité faible | ⚠️ Rendement faible |
| 16 | Précipitations insuffisantes **ET** Sol pauvre | ⚠️ Rendement faible |
| 17 | Précipitations excessives **ET** Sol pauvre | ⚠️ Rendement faible |
| 18 | Sol pauvre **ET** Humidité faible | ⚠️ Rendement faible |

### 📐 Fonctions d'Appartenance

**Humidité du Sol (0-100%)**
- Faible: Trapèze [0, 0, 20, 40]
- Moyenne: Triangle [30, 50, 70]
- Élevée: Trapèze [60, 80, 100, 100]

**Température (0-45°C)**
- Froide: Trapèze [0, 0, 8, 18]
- Optimale: Triangle [12, 22, 32]
- Chaude: Trapèze [28, 35, 45, 45]

**Précipitations (0-500mm)**
- Insuffisantes: Trapèze [0, 0, 50, 100]
- Adéquates: Triangle [80, 200, 350]
- Excessives: Trapèze [300, 400, 500, 500]

**Qualité du Sol (0-100)**
- Pauvre: Trapèze [0, 0, 25, 40]
- Moyenne: Triangle [30, 50, 70]
- Riche: Trapèze [60, 80, 100, 100]

**Rendement (0-100%)**
- Faible: Trapèze [0, 0, 20, 35]
- Moyen: Triangle [25, 50, 75]
- Élevé: Trapèze [65, 85, 100, 100]

## 🛠️ Technologies Utilisées

- **Backend**: Flask 3.0, Python 3.8+
- **Logique Floue**: scikit-fuzzy (Inférence Mamdani)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **API**: REST avec CORS
- **Design**: CSS moderne avec animations et thème sombre

## 📁 Structure du Projet

```
Projet_Logique_floue/
│
├── app.py                      # Point d'entrée principal (Factory Pattern)
├── config.py                   # Configuration centralisée
├── requirements.txt            # Dépendances Python
│
├── models/                     # Modèles de logique floue
│   ├── __init__.py
│   └── fuzzy_system.py        # FuzzyAgriculturalYieldPredictor
│
├── routes/                     # Routes de l'application
│   ├── __init__.py
│   ├── web.py                 # Routes web (interface)
│   └── api.py                 # Routes API REST
│
├── templates/                  # Templates HTML
│   └── index.html             # Page principale
│
├── static/                     # Fichiers statiques
│   ├── css/
│   │   └── style.css          # Styles CSS (thème sombre)
│   └── js/
│       └── main.js            # JavaScript interactif
│
└── logs/                       # Logs de l'application
    └── precipitation_app.log
```

## 🚀 Installation et Démarrage

### Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Installation

1. **Cloner ou télécharger le projet**

```bash
cd Projet_Logique_floue
```

2. **Créer un environnement virtuel** (recommandé)

```bash
python -m venv venv
```

3. **Activer l'environnement virtuel**

Windows (PowerShell):
```powershell
.\venv\Scripts\Activate.ps1
```

Windows (CMD):
```cmd
venv\Scripts\activate.bat
```

Linux/Mac:
```bash
source venv/bin/activate
```

4. **Installer les dépendances**

```bash
pip install -r requirements.txt
```

5. **Lancer l'application**

```bash
python app.py
```

ou sur Windows :
```bash
py app.py
```

6. **Accéder à l'application**

Ouvrir dans un navigateur : [http://127.0.0.1:5000](http://127.0.0.1:5000)

## 📡 API REST

### Endpoints Disponibles

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/health` | Vérifier l'état du serveur |
| POST | `/api/predict` | Prédire le rendement agricole |
| POST | `/api/batch-predict` | Prédictions en lot |
| GET | `/api/info` | Informations sur le système |

### Exemple de Requête

```bash
curl -X POST http://127.0.0.1:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "humidite_sol": 60,
    "temperature": 25,
    "precipitations": 150,
    "qualite_sol": 70
  }'
```

### Exemple de Réponse

```json
{
  "success": true,
  "data": {
    "rendement_pourcentage": 75.5,
    "rendement_tonnes_ha": 9.06,
    "niveau": "Rendement élevé",
    "memberships": {
      "humidite_sol": {"faible": 0.0, "moyenne": 0.6, "elevee": 0.4},
      "temperature": {"froide": 0.0, "optimale": 1.0, "chaude": 0.0},
      "precipitations": {"faibles": 0.0, "moderees": 1.0, "abondantes": 0.0},
      "qualite_sol": {"pauvre": 0.0, "moyenne": 0.4, "riche": 0.6}
    },
    "justification": "Conditions favorables pour un bon rendement..."
  }
}
```

## 🎨 Interface Utilisateur

L'interface propose :

- **4 sliders interactifs** pour ajuster les paramètres
- **Affichage en temps réel** des valeurs
- **Résultat visuel** avec jauge colorée
- **Barres de progression** pour les degrés d'appartenance
- **Justification textuelle** de la prédiction

## 📊 Interprétation des Résultats

| Rendement | Tonnes/ha | Interprétation |
|-----------|-----------|----------------|
| 0-33% | 0-4 t/ha | ⚠️ Rendement faible - Conditions défavorables |
| 34-66% | 4-8 t/ha | 📊 Rendement moyen - Conditions acceptables |
| 67-100% | 8-12 t/ha | ✅ Rendement élevé - Conditions optimales |

## 🔧 Configuration

Les paramètres sont configurables dans `config.py` :

```python
class Config:
    SECRET_KEY = 'votre-clé-secrète'
    DEBUG = False
    
class DevelopmentConfig(Config):
    DEBUG = True
```

## 📝 Auteur

**MOHAMED YASSIN DERBEL**

## 📄 Licence

Ce projet est sous licence MIT.

---

*Projet réalisé dans le cadre du cours de Logique Floue - Prédiction du Rendement Agricole*
