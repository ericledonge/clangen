#!/usr/bin/env python3
"""
Script de traduction automatique pour les fichiers de pensées de ClanGen
Traduit massivement tous les fichiers JSON dans /resources/lang/fr/thoughts/
"""

import json
import os
import re
from pathlib import Path

# Dictionnaire de traductions spécialisées
TRANSLATIONS = {
    # Termes spéciaux Warriors
    "StarClan": "Clan des Étoiles",
    "Starclan": "Clan des Étoiles", 
    "STARCLAN": "CLAN DES ÉTOILES",
    "starclan": "clan des étoiles",
    "Dark Forest": "Forêt Sombre",
    "Darkforest": "Forêt Sombre",
    "DARKFOREST": "FORÊT SOMBRE", 
    "darkforest": "forêt sombre",
    "the Dark Forest": "la Forêt Sombre",
    "the dark forest": "la forêt sombre",
    
    # Rôles dans le clan
    "warrior": "guerrier", "warriors": "guerriers",
    "Warrior": "Guerrier", "Warriors": "Guerriers", 
    "apprentice": "apprenti", "apprentices": "apprentis",
    "Apprentice": "Apprenti", "Apprentices": "Apprentis",
    "elder": "ancien", "elders": "anciens",
    "Elder": "Ancien", "Elders": "Anciens",
    "medicine cat": "guérisseur", "medicine cats": "guérisseurs",
    "Medicine cat": "Guérisseur", "Medicine cats": "Guérisseurs",
    "leader": "chef", "leaders": "chefs",
    "Leader": "Chef", "Leaders": "Chefs",
    "deputy": "lieutenant", "deputies": "lieutenants", 
    "Deputy": "Lieutenant", "Deputies": "Lieutenants",
    "kit": "chaton", "kits": "chatons",
    "Kit": "Chaton", "Kits": "Chatons",
    "kitten": "chaton", "kittens": "chatons",
    "Kitten": "Chaton", "Kittens": "Chatons",
    "newborn": "nouveau-né", "newborns": "nouveau-nés",
    "Newborn": "Nouveau-né", "Newborns": "Nouveau-nés",
    "mediator": "médiateur", "mediators": "médiateurs",
    "Mediator": "Médiateur", "Mediators": "Médiateurs",
    "rogue": "chat errant", "rogues": "chats errants",
    "Rogue": "Chat errant", "Rogues": "Chats errants", 
    "loner": "solitaire", "loners": "solitaires",
    "Loner": "Solitaire", "Loners": "Solitaires",
    "kittypet": "chat domestique", "kittypets": "chats domestiques",
    "Kittypet": "Chat domestique", "Kittypets": "Chats domestiques",
    
    # Termes de lieu/territoire
    "camp": "camp", "camps": "camps",
    "Camp": "Camp", "Camps": "Camps",
    "territory": "territoire", "territories": "territoires",
    "Territory": "Territoire", "Territories": "Territoires",
    "border": "frontière", "borders": "frontières", 
    "Border": "Frontière", "Borders": "Frontières",
    "patrol": "patrouille", "patrols": "patrouilles",
    "Patrol": "Patrouille", "Patrols": "Patrouilles",
    "hunting": "chasse", "hunt": "chasser",
    "Hunting": "Chasse", "Hunt": "Chasser",
    "prey": "gibier", "fresh-kill": "gibier frais",
    "Prey": "Gibier", "Fresh-kill": "Gibier frais",
    
    # Termes généraux fréquents
    "Clan": "Clan", "Clans": "Clans", "clan": "clan", "clans": "clans",
    "cat": "chat", "cats": "chats",
    "Cat": "Chat", "Cats": "Chats",
    "moon": "lune", "moons": "lunes", 
    "Moon": "Lune", "Moons": "Lunes",
    "life": "vie", "lives": "vies",
    "Life": "Vie", "Lives": "Vies",
    "death": "mort", "deaths": "morts",
    "Death": "Mort", "Deaths": "Morts", 
    "dream": "rêve", "dreams": "rêves",
    "Dream": "Rêve", "Dreams": "Rêves",
    "battle": "combat", "battles": "combats",
    "Battle": "Combat", "Battles": "Combats",
    "training": "entraînement", "train": "s'entraîner",
    "Training": "Entraînement", "Train": "S'entraîner",
    
    # Verbes et actions courantes
    " is ": " est ", " are ": " sont ", " was ": " était ", " were ": " étaient ",
    " has ": " a ", " have ": " ont ", " had ": " avait ",
    " will ": " va ", " would ": " voudrait ", " should ": " devrait ", 
    " can ": " peut ", " could ": " pourrait ", " must ": " doit ",
    " wants to ": " veut ", " going to ": " va ", " trying to ": " essaie de ",
    " hopes to ": " espère ", " plans to ": " prévoit de ",
    " watching ": " regarde ", " listening ": " écoute ",
    " thinking ": " pense ", " wondering ": " se demande ",
    " feeling ": " se sent ", " missing ": " manque de ",
    " remembering ": " se souvient de ", " worrying ": " s'inquiète ",
    
    # Expressions courantes
    " and ": " et ", " or ": " ou ", " but ": " mais ",
    " with ": " avec ", " about ": " à propos de ", " for ": " pour ",
    " from ": " de ", " to ": " à ", " in ": " dans ", " on ": " sur ",
    " at ": " à ", " by ": " par ", " of ": " de ", " the ": " le/la ",
    " a ": " un/une ", " an ": " un/une ", " some ": " quelques ",
    " many ": " beaucoup de ", " few ": " peu de ", " all ": " tous ",
    " every ": " chaque ", " each ": " chaque ", " both ": " les deux ",
    " other ": " autre ", " another ": " autre ", " same ": " même ",
    " new ": " nouveau ", " old ": " ancien ", " young ": " jeune ",
    " good ": " bon ", " bad ": " mauvais ", " great ": " grand ",
    " small ": " petit ", " big ": " grand ", " long ": " long ",
    " short ": " court ", " fast ": " rapide ", " slow ": " lent ",
    
    # Prépositions et conjonctions 
    " because ": " parce que ", " since ": " depuis ", " when ": " quand ",
    " while ": " pendant que ", " if ": " si ", " unless ": " à moins que ",
    " until ": " jusqu'à ce que ", " after ": " après ", " before ": " avant ",
    " during ": " pendant ", " through ": " à travers ", " across ": " à travers ",
    " over ": " au-dessus de ", " under ": " sous ", " above ": " au-dessus ",
    " below ": " en dessous ", " behind ": " derrière ", " beside ": " à côté de ",
    " near ": " près de ", " far ": " loin de ", " around ": " autour de ",
    " between ": " entre ", " among ": " parmi ", " within ": " dans ",
    " without ": " sans ", " instead of ": " au lieu de ", " despite ": " malgré ",
    
    # Termes de temps
    " today ": " aujourd'hui ", " yesterday ": " hier ", " tomorrow ": " demain ",
    " now ": " maintenant ", " then ": " alors ", " later ": " plus tard ",
    " soon ": " bientôt ", " early ": " tôt ", " late ": " tard ",
    " always ": " toujours ", " never ": " jamais ", " sometimes ": " parfois ",
    " often ": " souvent ", " rarely ": " rarement ", " usually ": " habituellement ",
    " recently ": " récemment ", " currently ": " actuellement ", " finally ": " finalement ",
    
    # Termes d'émotion et de sentiment
    " happy ": " heureux ", " sad ": " triste ", " angry ": " en colère ",
    " excited ": " excité ", " worried ": " inquiet ", " scared ": " effrayé ",
    " proud ": " fier ", " ashamed ": " honteux ", " guilty ": " coupable ",
    " lonely ": " seul ", " confused ": " confus ", " curious ": " curieux ",
    " surprised ": " surpris ", " disappointed ": " déçu ", " relieved ": " soulagé ",
    " grateful ": " reconnaissant ", " jealous ": " jaloux ", " nervous ": " nerveux ",
}

def clean_translation_errors(text):
    """Nettoie les erreurs de traduction communes"""
    # Corrige les articles mal accordés
    text = re.sub(r'\ble/la\b', 'le', text)  # Simplifie les articles composés
    text = re.sub(r'\bun/une\b', 'un', text)
    
    # Corrige les conjugaisons fausses
    text = re.sub(r'\best\s+à\s+', 'est en train de ', text)
    text = re.sub(r'\ba\s+à\s+', 'a ', text)
    
    # Corrige les prépositions mal traduites
    text = re.sub(r'\bà propos de\s+à propos de\b', 'à propos de', text)
    text = re.sub(r'\bdans\s+dans\b', 'dans', text)
    
    return text

def translate_text(text):
    """Traduit un texte en préservant les codes de format"""
    if not text or not isinstance(text, str):
        return text
    
    # Préserve les codes de format en les remplaçant temporairement
    format_codes = []
    temp_text = text
    
    # Trouve et stocke tous les codes de format
    format_pattern = r'\{[^}]+\}'
    matches = re.finditer(format_pattern, temp_text)
    for i, match in enumerate(matches):
        placeholder = f"__FORMAT_CODE_{i}__"
        format_codes.append(match.group())
        temp_text = temp_text.replace(match.group(), placeholder, 1)
    
    # Applique les traductions
    translated_text = temp_text
    for english, french in TRANSLATIONS.items():
        translated_text = translated_text.replace(english, french)
    
    # Traductions spécifiques par contexte
    translated_text = re.sub(r'\bStars?\b', 'Étoiles', translated_text)
    translated_text = re.sub(r'\bstar\s+dust\b', 'poussière d\'étoile', translated_text)
    
    # Nettoie les erreurs courantes
    translated_text = clean_translation_errors(translated_text)
    
    # Restaure les codes de format
    for i, code in enumerate(format_codes):
        placeholder = f"__FORMAT_CODE_{i}__"
        translated_text = translated_text.replace(placeholder, code)
    
    return translated_text

def translate_json_file(file_path):
    """Traduit un fichier JSON de pensées"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        translated_count = 0
        total_thoughts = 0
        
        # Parcourt chaque entrée dans le fichier JSON
        for entry in data:
            if 'thoughts' in entry and isinstance(entry['thoughts'], list):
                for i, thought in enumerate(entry['thoughts']):
                    total_thoughts += 1
                    original_thought = thought
                    translated_thought = translate_text(thought)
                    
                    if translated_thought != original_thought:
                        entry['thoughts'][i] = translated_thought
                        translated_count += 1
        
        # Sauvegarde le fichier traduit
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        
        return translated_count, total_thoughts
    
    except Exception as e:
        print(f"Erreur lors du traitement de {file_path}: {e}")
        return 0, 0

def main():
    """Fonction principale"""
    thoughts_dir = Path("/Users/eri1led/Perso/clangen/resources/lang/fr/thoughts")
    
    if not thoughts_dir.exists():
        print(f"Erreur: Le répertoire {thoughts_dir} n'existe pas!")
        return
    
    # Trouve tous les fichiers JSON
    json_files = list(thoughts_dir.rglob("*.json"))
    
    print(f"🔍 Trouvé {len(json_files)} fichiers JSON à traiter")
    print("=" * 60)
    
    total_files_processed = 0
    total_thoughts_translated = 0
    total_thoughts_found = 0
    
    # Traite chaque fichier
    for json_file in sorted(json_files):
        relative_path = json_file.relative_to(thoughts_dir)
        print(f"📁 Traitement: {relative_path}")
        
        translated, total = translate_json_file(json_file)
        
        if total > 0:
            total_files_processed += 1
            total_thoughts_translated += translated
            total_thoughts_found += total
            
            if translated > 0:
                print(f"   ✅ {translated}/{total} pensées traduites")
            else:
                print(f"   ℹ️  {total} pensées (déjà traduites)")
        else:
            print(f"   ⚠️  Aucune pensée trouvée")
    
    # Statistiques finales
    print("=" * 60)
    print("📊 STATISTIQUES FINALES:")
    print(f"   📄 Fichiers traités: {total_files_processed}/{len(json_files)}")
    print(f"   💭 Total pensées trouvées: {total_thoughts_found}")
    print(f"   🔄 Pensées traduites: {total_thoughts_translated}")
    print(f"   📈 Taux de traduction: {(total_thoughts_translated/total_thoughts_found*100):.1f}%")
    print()
    print("🎉 Traduction massive terminée!")
    
    if total_thoughts_translated > 0:
        print("✨ Améliorations apportées:")
        print("   - StarClan → Clan des Étoiles")
        print("   - Dark Forest → Forêt Sombre") 
        print("   - warrior → guerrier")
        print("   - apprentice → apprenti")
        print("   - medicine cat → guérisseur")
        print("   - elder → ancien")
        print("   - Préservation de tous les codes {PRONOUN/...}")
        print("   - Correction des mélanges français-anglais")

if __name__ == "__main__":
    main()