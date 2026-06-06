import matplotlib
matplotlib.use('Agg') # Évite les crashs d'affichage sur macOS
import matplotlib.pyplot as plt
import os

def generate_match_stats_image(team_home, team_away, stats_data, output_filename="match_stats.png"):
    """
    Prend un dictionnaire de statistiques et génère une image miroir 
    parfaite pour X (Twitter) aux couleurs de @FootGPTia.
    """
    # 1. Configuration du thème sombre (Background #111625)
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(10, 6), facecolor='#111625')
    ax.set_facecolor('#111625')
    
    # 2. Préparation des données
    categories = list(stats_data.keys())
    home_values = [stats_data[cat]['home'] for cat in categories]
    away_values = [stats_data[cat]['away'] for cat in categories]
    y_pos = list(range(len(categories)))
    
    # 3. Tracé des barres horizontales (Effet miroir)
    ax.barh(y_pos, [-v for v in home_values], align='center', color='#00ff88', label=team_home, height=0.4)
    ax.barh(y_pos, away_values, align='center', color='#00e1ff', label=team_away, height=0.4)
    
    # 4. Nettoyage et design des axes
    ax.set_yticks(y_pos)
    ax.set_yticklabels(categories, fontsize=12, fontweight='bold', ha='center')
    ax.get_xaxis().set_visible(False) 
    
    # Retrait des bordures de la boîte du graphique
    for spine in ax.spines.values():
        spine.set_visible(False)
        
    # 5. Ajout des valeurs chiffrées à l'extrémité de chaque barre
    max_val = max(max(home_values), max(away_values)) if home_values and away_values else 1
    offset = max_val * 0.04
    
    for i, (h_val, a_val) in enumerate(zip(home_values, away_values)):
        ax.text(-h_val - offset, i, str(h_val), ha='right', va='center', color='white', fontweight='bold', fontsize=12)
        ax.text(a_val + offset, i, str(a_val), ha='left', va='center', color='white', fontweight='bold', fontsize=12)
            
    # 6. Titre du Match (Sans émoji pour éviter le Warning sur Mac)
    ax.set_title(f"{team_home.upper()} vs {team_away.upper()} — LIVE ANALYTICS", 
                 fontsize=14, fontweight='bold', color='white', pad=25)
    
    # 7. Sauvegarde sécurisée dans le dossier racine du script
    plt.tight_layout()
    
    # Récupère le chemin absolu du dossier où se trouve visualizer.py
    current_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(current_dir, output_filename)
    
    plt.savefig(output_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"🎨 [Visualizer] Image générée avec succès ici : {output_path}")

# --- Test autonome du fichier ---
if __name__ == "__main__":
    mock_data = {
        'Tirs Cadrés': {'home': 6, 'away': 4},
        'Possession (%)': {'home': 55, 'away': 45},
        'Corners': {'home': 5, 'away': 2},
        'Fautes': {'home': 12, 'away': 9}
    }
    generate_match_stats_image("France", "Allemagne", mock_data, "test_design.png")