import os
from dotenv import load_dotenv
from engine import FootGPTiaEngine
from visualizer import generate_match_stats_image

# Charge les variables d'environnement depuis le fichier .env
load_dotenv()

def run_pipeline():
    # 1. Récupération sécurisée de la clé API
    API_KEY = os.getenv("SPORT_API_KEY")
    
    if not API_KEY or API_KEY == "METS_TA_VRAIE_CLE_RAPIDAPI_ICI":
        print("❌ Erreur : La clé SPORT_API_KEY n'est pas configurée dans le fichier .env")
        return

    # 2. Initialisation de l'Engine
    engine = FootGPTiaEngine(api_key=API_KEY)
    
    print("🔄 [Pipeline] Recherche des matchs programmés aujourd'hui...")
    matches = engine.fetch_today_matches()
    
    if not matches:
        print("❌ Aucun match trouvé pour aujourd'hui.")
        return
        
    # 3. FILTRAGE : Uniquement la Coupe du Monde Masculine
    selected_match = None
    selected_stats = None
    
    print("🔍 [Pipeline] Filtrage pour trouver uniquement les matchs de la Coupe du Monde...")
    for match in matches:
        tournament_name = match.get("tournament", {}).get("name", "")
        
        # Filtre strict : on veut la World Cup mais PAS les matchs féminins (Women)
        if "world cup" not in tournament_name.lower() or "women" in tournament_name.lower():
            continue  
            
        home_name = match["homeTeam"]["name"]
        away_name = match["awayTeam"]["name"]
        event_id = match["id"]
        
        print(f"🏆 Match CDM détecté : {home_name} vs {away_name} ({tournament_name})")
        
        # Tentative de récupération des stats en temps réel
        stats = engine.get_cleaned_stats(event_id)
        if stats: 
            selected_match = match
            selected_stats = stats
            break 
            
    if not selected_match or not selected_stats:
        print("⚠️ Aucun match de Coupe du Monde (avec stats disponibles) ne tourne en ce moment.")
        print("💡 Le pipeline est prêt pour le 11 juin !")
        return

    # 4. Génération du visuel de match
    team_home = selected_match["homeTeam"]["name"]
    team_away = selected_match["awayTeam"]["name"]
    output_img_name = f"cdm_{team_home.lower()}_{team_away.lower()}.png"
    
    print(f"🚀 [Pipeline] Génération de l'infographie pour {team_home} vs {team_away}...")
    generate_match_stats_image(team_home, team_away, selected_stats, output_filename=output_img_name)
    print("🏁 Pipeline exécuté avec succès en local !")

if __name__ == "__main__":
    run_pipeline()