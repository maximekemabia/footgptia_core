# FootGPTia Core ⚽🤖

Pipeline de Data Engineering et de Data Visualization pour automatiser la génération d'infographies de statistiques de football en temps réel pour la Coupe du Monde 2026.

## Architecture du Projet
- `engine.py` : Connexion à l'API SportAPI7 et nettoyage des données.
- `visualizer.py` : Génération des graphiques miroir stylisés avec Matplotlib (Thème sombre & néon).
- `app.py` : Orchestrateur principal du pipeline.

## Installation
1. Cloner le projet
2. Installer les dépendances : `pip install requests matplotlib python-dotenv`
3. Créer un fichier `.env` basé sur le modèle configuré.