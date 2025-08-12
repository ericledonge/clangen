#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de traduction automatique pour les fichiers d'événements de ClanGen
Traduit les textes anglais vers le français tout en préservant les codes de remplacement
"""

import json
import os
import re
from pathlib import Path

# Dictionnaire de traductions communes pour les événements de jeu
COMMON_TRANSLATIONS = {
    # Termes généraux du jeu
    "StarClan": "Clan des Étoiles",
    "Dark Forest": "Forêt Sombre",
    "Clan": "Clan",
    "warrior": "guerrier",
    "warriors": "guerriers",
    "apprentice": "apprenti",
    "apprentices": "apprentis",
    "elder": "ancien",
    "elders": "anciens",
    "kitten": "chaton",
    "kittens": "chatons",
    "kit": "chaton",
    "kits": "chatons",
    "leader": "chef",
    "deputy": "lieutenant",
    "medicine cat": "guérisseur",
    "mediator": "médiateur",
    
    # Saisons
    "Newleaf": "Saison-des-nouvelles-feuilles",
    "Greenleaf": "Saison-verte",
    "Leaf-fall": "Saison-des-feuilles-qui-tombent",
    "Leaf-bare": "Saison-des-feuilles-nues",
    
    # Termes communs
    "moon": "lune",
    "moons": "lunes",
    "prey": "proie",
    "fresh-kill": "gibier frais",
    "camp": "camp",
    "territory": "territoire",
    "border": "frontière",
    "patrol": "patrouille",
    "hunting": "chasse",
    "battle": "bataille",
    "fight": "combat",
    "war": "guerre",
    "peace": "paix",
    "gathering": "Assemblée",
    
    # Actions et états
    "died": "est mort",
    "dies": "meurt",
    "injured": "blessé",
    "sick": "malade",
    "pregnant": "enceinte",
    "gave birth": "a donné naissance",
    "became mates": "sont devenus compagnons",
    "became mate": "est devenu compagnon",
    "mates": "compagnons",
    "mate": "compagnon",
    
    # Termes de catastrophes
    "drought": "sécheresse",
    "flood": "inondation",
    "fire": "feu",
    "wildfire": "feu de forêt",
    "blizzard": "tempête de neige",
    "famine": "famine",
    "disease": "maladie",
    "plague": "peste",
}

def translate_text(text):
    """
    Traduit un texte anglais vers le français en préservant les codes de remplacement
    """
    if not text or not isinstance(text, str):
        return text
    
    # Préserver les codes de remplacement (ex: {PRONOUN/m_c/subject})
    placeholder_pattern = r'\{[^}]+\}'
    placeholders = re.findall(placeholder_pattern, text)
    
    # Remplacer temporairement les placeholders
    temp_text = text
    for i, placeholder in enumerate(placeholders):
        temp_text = temp_text.replace(placeholder, f"PLACEHOLDER_{i}")
    
    # Traductions communes
    for english, french in COMMON_TRANSLATIONS.items():
        temp_text = re.sub(r'\b' + re.escape(english) + r'\b', french, temp_text, flags=re.IGNORECASE)
    
    # Restaurer les placeholders
    for i, placeholder in enumerate(placeholders):
        temp_text = temp_text.replace(f"PLACEHOLDER_{i}", placeholder)
    
    return temp_text

def translate_json_recursive(data):
    """
    Traduit récursivement tous les textes dans une structure JSON
    """
    if isinstance(data, dict):
        translated = {}
        for key, value in data.items():
            # Ne pas traduire les clés, seulement les valeurs
            if isinstance(value, str) and key in ['event_text', 'text', 'reg_death', 'intro_text', 'decline_text', 'success_text', 'fail_text']:
                translated[key] = translate_text(value)
            else:
                translated[key] = translate_json_recursive(value)
        return translated
    elif isinstance(data, list):
        return [translate_json_recursive(item) for item in data]
    elif isinstance(data, str):
        # Pour les listes de textes génériques
        return translate_text(data)
    else:
        return data

def translate_json_file(file_path):
    """
    Traduit un fichier JSON
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        translated_data = translate_json_recursive(data)
        
        # Sauvegarder le fichier traduit
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(translated_data, f, ensure_ascii=False, indent=2)
        
        return True
    except Exception as e:
        print(f"Erreur lors de la traduction de {file_path}: {e}")
        return False

def main():
    """
    Fonction principale pour traiter tous les fichiers JSON
    """
    events_dir = Path("/Users/eri1led/Perso/clangen/resources/lang/fr/events/")
    
    if not events_dir.exists():
        print(f"Le dossier {events_dir} n'existe pas.")
        return
    
    json_files = list(events_dir.rglob("*.json"))
    print(f"Trouvé {len(json_files)} fichiers JSON à traiter.")
    
    # Fichiers déjà traduits (partiellement ou complètement)
    already_translated = [
        "war.json",
        "disasters/forest.json", 
        "death/death_reactions/clan_reaction.json",
        "relationship_events/become_mates.json"
    ]
    
    translated_count = 0
    
    for file_path in json_files:
        relative_path = file_path.relative_to(events_dir)
        
        # Ignorer les fichiers déjà traduits
        if any(str(relative_path).endswith(already) for already in already_translated):
            print(f"Ignoré (déjà traduit): {relative_path}")
            continue
        
        print(f"Traduction de: {relative_path}")
        
        if translate_json_file(file_path):
            translated_count += 1
            print(f"✓ Traduit: {relative_path}")
        else:
            print(f"✗ Échec: {relative_path}")
    
    print(f"\nTerminé! {translated_count} fichiers traduits sur {len(json_files)} fichiers au total.")

if __name__ == "__main__":
    main()