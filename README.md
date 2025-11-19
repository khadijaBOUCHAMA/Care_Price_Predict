# Car Price Predictor

Une application web qui prédit le prix de vente d'une voiture en fonction de ses caractéristiques.

## 🎯 Fonctionnalités

- **Prédiction automatique** : Estimez le prix d'une voiture instantanément
- **Interface intuitive** : Formulaire simple et ergonomique
- **Chargement dynamique** : Les modèles de voitures se chargent selon la marque sélectionnée
- **Support multi-marques** : Données sur de nombreuses marques et modèles automobiles

## 📊 Caractéristiques d'entrée

L'application prend en compte les paramètres suivants pour prédire le prix :

- **Marque de la voiture** (company)
- **Modèle de la voiture** (name)
- **Année d'achat** (year)
- **Type de carburant** (fuel_type : essence, diesel, CNG, etc.)
- **Kilométrage** (kms_driven)

## 🏗️ Architecture

### Backend

- **Framework** : Flask
- **Modèle ML** : Régression Linéaire (Linear Regression)
- **Sérialisation** : Pickle

### Frontend

- **Framework** : HTML5, CSS3, JavaScript
- **UI Library** : Bootstrap 4.5
- **jQuery** : Pour les requêtes AJAX

## 📁 Structure du projet

```
Care_Price_Predict/
├── application.py              # Application Flask principale
├── requirements.txt            # Dépendances Python
├── LinearRegressionModel.pkl   # Modèle ML entraîné
├── Cleaned_Care.csv           # Dataset de données de voitures
├── quikr_car.csv             # Source de données brutes
├── templates/
│   └── index.html            # Interface utilisateur
└── static/
    ├── css/
    │   └── style.css         # Styles personnalisés
    └── images/               # Images du projet
```

## 🚀 Démarrage rapide

### Prérequis

- Python 3.6+
- pip (gestionnaire de paquets Python)

### Installation

1. **Clonez le repository** (si applicable)

2. **Installez les dépendances** :
```bash
pip install -r requirements.txt
```

3. **Lancez l'application** :
```bash
python application.py
```

4. **Accédez à l'application** :
Ouvrez votre navigateur et allez à `http://localhost:5000`

## 📦 Dépendances principales

- **Flask** (1.1.2) : Framework web
- **Flask-Cors** (3.0.8) : Support CORS
- **pandas** (1.0.4) : Manipulation de données
- **numpy** (1.18.5) : Calculs numériques
- **scikit-learn** (0.22.2) : Machine Learning
- **gunicorn** (20.0.4) : Serveur WSGI pour la production

## 💡 Utilisation

1. Sélectionnez la **marque** de la voiture
2. Le **modèle** se met à jour automatiquement selon la marque
3. Remplissez les autres détails (année, type de carburant, kilométrage)
4. Cliquez sur **"Predict Price"**
5. Le prix estimé s'affiche dans la section "Prediction"

## 🤖 Modèle Machine Learning

- **Type** : Régression Linéaire
- **Fichier** : `LinearRegressionModel.pkl`
- **Données d'entraînement** : `Cleaned_Care.csv`
- **Variables de sortie** : Prix estimé en dollars

## 🔧 Points d'extension

- **Améliorer la précision** : Utiliser des modèles plus avancés (Random Forest, XGBoost)
- **Ajouter des features** : Couleur, type de transmission, nombre de propriétaires
- **Déploiement** : Préparer pour Heroku, AWS, ou autre plateforme cloud
- **Base de données** : Intégrer une base de données pour l'historique des prédictions

## ⚠️ Notes de développement

- Le modèle est chargé au démarrage de l'application
- Les données sont lues depuis CSV à chaque lancement
- CORS est activé pour les appels cross-origin
- Les prédictions retournent des valeurs en dollars avec 2 décimales



**Besoin d'aide ?** Consultez les sources de données ou entraînez à nouveau le modèle avec vos propres données en utilisant scikit-learn.
