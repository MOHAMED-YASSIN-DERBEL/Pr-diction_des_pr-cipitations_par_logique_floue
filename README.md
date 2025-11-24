# 🌧️ Système de Prédiction des Précipitations par Logique Floue

Application web professionnelle utilisant la logique floue pour prédire les précipitations météorologiques à partir de la température, pression atmosphérique et humidité.

## 📋 Aperçu du Projet

Ce système expert utilise **11 règles floues** pour analyser les conditions météorologiques et fournir une prédiction fiable du niveau de précipitations. L'application propose à la fois une interface web interactive et une API REST complète.

### ✨ Fonctionnalités Principales

- 🎯 **Prédiction précise** basée sur la logique floue (Mamdani)
- 🎨 **Interface moderne** avec design responsive
- 📊 **Visualisation des degrés d'appartenance** pour chaque variable
- 🔍 **Justifications détaillées** des prédictions
- 🚀 **API REST complète** pour l'intégration
- 📱 **Compatible mobile** et tous navigateurs
- ⚡ **Performance optimisée** avec validation en temps réel

## 🛠️ Technologies Utilisées

- **Backend**: Flask 3.0, Python 3.8+
- **Logique Floue**: scikit-fuzzy
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **API**: REST avec CORS
- **Design**: CSS moderne avec animations

## 📁 Structure du Projet

```
Projet_Logique_floue/
│
├── app.py                      # Point d'entrée principal (Factory Pattern)
├── config.py                   # Configuration centralisée
├── requirements.txt            # Dépendances Python
├── .env.example               # Variables d'environnement
├── .gitignore                 # Fichiers à ignorer
│
├── models/                    # Modèles de logique floue
│   ├── __init__.py
│   └── fuzzy_system.py       # Système expert flou
│
├── routes/                    # Routes de l'application
│   ├── __init__.py
│   ├── web.py                # Routes web (interface)
│   └── api.py                # Routes API REST
│
├── templates/                 # Templates HTML
│   └── index.html            # Page principale
│
├── static/                    # Fichiers statiques
│   ├── css/
│   │   └── style.css         # Styles CSS
│   └── js/
│       └── main.js           # JavaScript
│
└── logs/                      # Logs de l'application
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

5. **Configurer les variables d'environnement** (optionnel)

```bash
cp .env.example .env
# Éditer .env avec vos paramètres
```

### Démarrage

**Mode développement:**

```bash
python app.py
```

L'application sera accessible à: **http://localhost:5000**

**Mode production (avec Gunicorn):**

```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 📖 Utilisation

### Interface Web

1. Ouvrir http://localhost:5000 dans votre navigateur
2. Ajuster les curseurs ou saisir les valeurs:
   - **Température**: 0-40°C
   - **Pression**: 950-1050 hPa
   - **Humidité**: 0-100%
3. Cliquer sur "Calculer la Prédiction"
4. Consulter les résultats détaillés:
   - Probabilité de précipitation (%)
   - Catégorie (Faible/Moyenne/Élevée)
   - Analyse détaillée
   - Degrés d'appartenance

### API REST

#### 1. Health Check

```http
GET /api/health
```

**Réponse:**
```json
{
  "success": true,
  "status": "healthy",
  "service": "Precipitation Prediction API",
  "version": "1.0.0"
}
```

#### 2. Prédiction Simple

```http
POST /api/predict
Content-Type: application/json

{
  "temperature": 25.0,
  "pression": 1013.0,
  "humidite": 70.0
}
```

**Réponse:**
```json
{
  "success": true,
  "precipitation_value": 52.34,
  "precipitation_category": "Moyenne",
  "justification": "L'humidité est élevée (70%)...",
  "inputs": {
    "temperature": 25.0,
    "pression": 1013.0,
    "humidite": 70.0
  },
  "memberships": {
    "temperature": {
      "basse": 0.0,
      "moyenne": 0.5,
      "haute": 0.5
    },
    ...
  }
}
```

#### 3. Prédictions en Lot

```http
POST /api/batch-predict
Content-Type: application/json

{
  "predictions": [
    {"temperature": 25, "pression": 1013, "humidite": 70},
    {"temperature": 15, "pression": 990, "humidite": 85}
  ]
}
```

#### 4. Informations Système

```http
GET /api/info
```

### Exemples avec cURL

**Prédiction simple:**

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d "{\"temperature\": 20, \"pression\": 1000, \"humidite\": 80}"
```

**Avec Python:**

```python
import requests

url = "http://localhost:5000/api/predict"
data = {
    "temperature": 20.0,
    "pression": 1000.0,
    "humidite": 80.0
}

response = requests.post(url, json=data)
result = response.json()

print(f"Probabilité: {result['precipitation_value']}%")
print(f"Catégorie: {result['precipitation_category']}")
```

## 🧠 Système de Logique Floue

### Variables d'Entrée

1. **Température** (0-40°C)
   - Basse: 0-15°C
   - Moyenne: 10-30°C
   - Haute: 25-40°C

2. **Pression Atmosphérique** (950-1050 hPa)
   - Basse: 950-1005 hPa
   - Moyenne: 995-1025 hPa
   - Haute: 1020-1050 hPa

3. **Humidité Relative** (0-100%)
   - Faible: 0-45%
   - Moyenne: 35-75%
   - Élevée: 65-100%

### Variable de Sortie

**Précipitation** (0-100%)
- Faible: 0-40%
- Moyenne: 30-70%
- Élevée: 60-100%

### Règles Floues (11 règles)

1. Humidité élevée + Pression basse → Précipitation élevée
2. Humidité élevée + Pression moyenne + Température basse → Précipitation élevée
3. Humidité élevée + Température moyenne + Pression basse → Précipitation élevée
4. Humidité moyenne + Pression basse → Précipitation moyenne
5. Humidité élevée + Pression haute → Précipitation moyenne
6. Humidité moyenne + Pression moyenne + Température basse → Précipitation moyenne
7. Température haute + Humidité moyenne + Pression moyenne → Précipitation moyenne
8. Humidité faible → Précipitation faible
9. Pression haute + Humidité moyenne → Précipitation faible
10. Pression haute + Humidité faible → Précipitation faible
11. Température haute + Humidité faible → Précipitation faible

## 🎨 Captures d'Écran

### Interface Principale
- Design moderne avec thème sombre
- Sliders interactifs pour saisie rapide
- Visualisation en temps réel

### Résultats de Prédiction
- Affichage clair du pourcentage
- Barre de progression colorée
- Justification détaillée
- Graphiques des degrés d'appartenance

## 🔧 Configuration Avancée

### Variables d'Environnement (.env)

```env
FLASK_ENV=development        # development ou production
DEBUG=True                   # True pour debug, False pour production
SECRET_KEY=your-secret-key   # Clé secrète Flask
HOST=0.0.0.0                # Hôte d'écoute
PORT=5000                   # Port d'écoute
LOG_LEVEL=INFO              # Niveau de logging
```

### Personnalisation du Système Flou

Modifier `models/fuzzy_system.py` pour:
- Ajouter/modifier des règles floues
- Ajuster les fonctions d'appartenance
- Changer les plages de valeurs

### Personnalisation du Design

Modifier `static/css/style.css` pour:
- Changer les couleurs (variables CSS)
- Adapter le layout responsive
- Personnaliser les animations

## 📊 Logging

Les logs sont sauvegardés dans `logs/precipitation_app.log` avec rotation automatique (10 fichiers × 10 MB).

**Format des logs:**
```
[2025-11-24 10:30:45] INFO in fuzzy_system: Système de logique floue initialisé
[2025-11-24 10:31:12] INFO in fuzzy_system: Prédiction réussie: 65.5% (Moyenne)
```

## 🐛 Débogage

### Problèmes Courants

**1. Module non trouvé**
```bash
pip install -r requirements.txt
```

**2. Port déjà utilisé**
```bash
# Changer le port dans .env ou
python app.py  # Il utilisera un port alternatif
```

**3. Erreur de validation**
- Vérifier que les valeurs sont dans les plages acceptées
- Consulter les logs dans `logs/precipitation_app.log`

## 🧪 Tests

### Test de l'API

```bash
# Test health check
curl http://localhost:5000/api/health

# Test prédiction
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d "{\"temperature\": 20, \"pression\": 1013, \"humidite\": 60}"
```

## 📈 Améliorations Futures

- [ ] Historique des prédictions
- [ ] Export des résultats (PDF, CSV)
- [ ] Comparaison avec données réelles
- [ ] Machine Learning pour optimiser les règles
- [ ] Support multi-langues
- [ ] Mode hors-ligne (PWA)
- [ ] Notifications push
- [ ] Intégration avec APIs météo

## 🤝 Contribution

Les contributions sont les bienvenues! N'hésitez pas à:
1. Fork le projet
2. Créer une branche (`git checkout -b feature/amelioration`)
3. Commit vos changements (`git commit -m 'Ajout fonctionnalité'`)
4. Push vers la branche (`git push origin feature/amelioration`)
5. Ouvrir une Pull Request

## 📝 Licence

Ce projet est développé à des fins éducatives et de recherche.

## 👨‍💻 Auteur

Projet de prédiction météorologique par logique floue
Développé avec ❤️ et Python

## 📞 Support

Pour toute question ou problème:
- Consulter la documentation
- Vérifier les logs
- Ouvrir une issue sur le dépôt

## 🙏 Remerciements

- scikit-fuzzy pour le moteur de logique floue
- Flask pour le framework web
- Font Awesome pour les icônes
- La communauté Python

---

**Bon codage! 🚀**
