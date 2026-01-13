Customer Revenue Intelligence & Forecasting System

Description :

Ce projet est un système complet d'intelligence client et de prévision des revenus pour les entreprises e-commerce. Il permet de :

Nettoyer et préparer les données clients, commandes et paiements.

Effectuer du feature engineering (RFM : Recency, Frequency, Monetary, délais de livraison, traitement des commandes).

Analyser le comportement des clients.

Prévoir les revenus futurs.

Visualiser les données et prévisions via un dashboard interactif Streamlit.

Structure du projet :

Customer_Revenue_Intelligence_Forecasting_System/
│
├── data/
│   ├── raw/           # Données brutes téléchargées depuis Kaggle
│   └── processed/     # Données nettoyées et fichiers générés (RFM, forecasts, etc.)
├── notebooks/         # Notebook principal (.ipynb) pour l'analyse et feature engineering
├── dashboard/         # Dashboard Streamlit
│   └── app.py         # Script principal Streamlit
├── scripts/           # Scripts Python pour ETL, RFM, forecasting
├── requirements.txt   # Bibliothèques Python nécessaires
├── README.md          # Documentation du projet
└── .gitignore         # Fichiers à ignorer par Git

Fonctionnalités principales

Nettoyage des données :

Suppression des valeurs manquantes.

Conversion des dates.

Agrégation des paiements par commande.

Feature engineering :

RFM : Recency, Frequency, Monetary

Délais de livraison réels vs estimés

Délais de traitement par transporteur

Features temporelles : jour, semaine, mois, heure

Analyse client :

Segmentation possible via RFM (optionnel)

Prévision des revenus :

Revenus historiques par mois

Modèle de prévision simple basé sur les tendances

Dashboard interactif Streamlit :

Graphique Recency vs Monetary

Distribution de la fréquence des achats

Revenus mensuels historiques

Prévisions des revenus futurs

Installation et exécution :

Cloner le projet :

git clone https://github.com/ton-utilisateur/Customer_Revenue_Intelligence_Forecasting_System.git
cd Customer_Revenue_Intelligence_Forecasting_System

Installer les dépendances :

pip install -r requirements.txt

Exécuter le notebook :

Ouvrir notebooks/Customer_Revenue_Analysis.ipynb dans Jupyter Notebook ou VS Code.

Exécuter toutes les cellules pour générer les fichiers traités dans data/processed/ :

clean_revenue_data.csv

rfm_features.csv

revenue_forecast.csv

Lancer le dashboard Streamlit :

cd dashboard
streamlit run app.py

Remarques importantes :

Chemins de fichiers : tous les scripts doivent pointer vers les bons dossiers (data/raw et data/processed).

Données brutes : à télécharger depuis Kaggle pour Olist Brazil E-Commerce.

Données traitées : le projet génère automatiquement les fichiers CSV dans data/processed.

Compatibilité : Python 3.10+, Streamlit 1.29+, Pandas 2.1+, Scikit-learn 1.3+.

Dashboard Streamlit :

Graphique Recency vs Monetary

Histogramme de la fréquence des achats

Revenus mensuels historiques

Prévisions des revenus futurs

Références :

Olist Brazil E-Commerce dataset - Kaggle

Documentation Pandas, Scikit-learn, Streamlit

Méthodologie RFM pour la segmentation client

Auteur :

Rabah Youcef Med Elkhalil

Ingénieur en météorologie, passionné de Data Science et Analytics

GitHub : rabahyoucef

Email : rvbahyoucef@gmail.com
