import requests
from datetime import date
import os
from dotenv import load_dotenv

# Charge les variables d'environnement au cas où on lance engine.py tout seul
load_dotenv()

class FootGPTiaEngine:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://sportapi7.p.rapidapi.com"
        self.headers = {
            "X-RapidAPI-Key": self.api_key,
            "X-RapidAPI-Host": "sportapi7.p.rapidapi.com",
        }

    def fetch_today_matches(self):
        """
        Étape 1 : Récupère tous les matchs programmés aujourd'hui
        """
        today_str = date.today().strftime("%Y-%m-%d")
        url = f"{self.base_url}/api/v1/sport/football/scheduled-events/{today_str}"
        
        try:
            response = requests.get(url, headers=self.headers)
            if response.status_code != 200:
                print(f"❌ Erreur lors de la récupération des matchs ({response.status_code})")
                return []
            
            events = response.json().get("events", [])
            print(f"⚽ [Engine] {len(events)} matchs de football trouvés aujourd'hui.")
            return events
        except Exception as e:
            print(f"❌ Erreur de connexion Étape 1 : {e}")
            return []

    def get_cleaned_stats(self, event_id):
        """
        Étape 2 : Récupère les statistiques du match et les nettoie 
        pour qu'elles soient prêtes pour le Visualizer.
        """
        url = f"{self.base_url}/api/v1/event/{event_id}/statistics"
        
        try:
            response = requests.get(url, headers=self.headers)
            if response.status_code != 200:
                print(f"⚠️ Impossible de récupérer les stats pour l'event {event_id} (Code {response.status_code})")
                return None
            
            raw_data = response.json()
            periods = raw_data.get("statistics", [])
            
            if not periods:
                print(f"📊 [Engine] Pas encore de statistiques disponibles pour l'event {event_id}.")
                return None

            # On prend la première période (qui correspond au match complet global)
            main_period = periods[0]
            
            target_metrics = {
                "Ball possession": "Possession (%)",
                "Total shots": "Total Tirs",
                "Shots on target": "Tirs Cadrés",
                "Corner kicks": "Corners",
                "Fouls": "Fautes",
                "Passes": "Passes Tentées"
            }
            
            cleaned_stats = {}
            
            for group in main_period.get("groups", []):
                for item in group.get("statisticsItems", []):
                    metric_name = item.get("name")
                    
                    if metric_name in target_metrics:
                        french_label = target_metrics[metric_name]
                        
                        home_val = str(item.get("home")).replace("%", "")
                        away_val = str(item.get("away")).replace("%", "")
                        
                        cleaned_stats[french_label] = {
                            "home": int(home_val) if home_val.isdigit() else 0,
                            "away": int(away_val) if away_val.isdigit() else 0
                        }
                        
            return cleaned_stats

        except Exception as e:
            print(f"❌ Erreur lors de l'extraction des statistiques : {e}")
            return None

# --- Zone de Test Sécurisée ---
if __name__ == "__main__":
    # Récupération sécurisée depuis le fichier .env (Plus rien en dur !)
    KEY_FROM_ENV = os.getenv("SPORT_API_KEY")
    
    if not KEY_FROM_ENV or KEY_FROM_ENV == "METS_TA_VRAIE_CLE_RAPIDAPI_ICI":
        print("❌ Erreur de test : Configure d'abord ta clé dans le fichier .env")
    else:
        print("🔐 Clé API chargée de manière sécurisée depuis le .env")
        engine = FootGPTiaEngine(api_key=KEY_FROM_ENV)
        matches = engine.fetch_today_matches()
        
        if matches:
            first_match = matches[0]
            print(f"Testing match: {first_match['homeTeam']['name']} vs {first_match['awayTeam']['name']}")
            stats = engine.get_cleaned_stats(first_match['id'])
            print("Stats nettoyées :", stats)