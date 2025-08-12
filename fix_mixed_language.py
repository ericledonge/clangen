#!/usr/bin/env python3
"""
Script pour corriger automatiquement les mélanges français-anglais
dans les fichiers de traduction
"""

import json
import os
import re
from pathlib import Path

def fix_mixed_text(text):
    """Corrige les mélanges français-anglais dans un texte"""
    if not isinstance(text, str):
        return text
    
    # Patterns de correction pour les mélanges identifiés
    corrections = [
        # Pattern principal: "Newleaf has brought nouveau/nouvelle life à ... territory, et ... heads out à gather fresh ... pour the stores"
        (r"Newleaf has brought nouveau/nouvelle life à (.+?)'s territory, et (.+?) heads out à gather fresh (.+?) pour the stores",
         r"La saison nouvelle a apporté une nouvelle vie au territoire de \1, et \2 part cueillir du \3 frais pour les réserves"),
        
        # Patterns pour les variations avec apprentice
        (r"Newleaf has brought nouveau/nouvelle life à (.+?)'s territory, et (.+?) heads out à gather fresh (.+?) pour the stores avec (.+?)\.",
         r"La saison nouvelle a apporté une nouvelle vie au territoire de \1, et \2 part cueillir du \3 frais pour les réserves avec \4."),
        
        # Patterns pour les variations avec patrouille
        (r"Newleaf has brought nouveau/nouvelle life à (.+?)'s territory, et (.+?) heads out à gather fresh (.+?) pour the stores avec a patrol de (.+?) à assist (.+?)\.",
         r"La saison nouvelle a apporté une nouvelle vie au territoire de \1, et \2 part cueillir du \3 frais pour les réserves avec une patrouille de \4 pour l'aider."),
        
        # Corrections pour les textes de déclin
        (r"second thoughts about leaving (.+?) patients behind, et (.+?) à go another day",
         r"des doutes à laisser ses patients derrière, et \2 de partir un autre jour"),
        
        (r"second thoughts about leaving (.+?) patients behind, especially avec (.+?) aussi bringing (.+?) apprentice, et (.+?) à go another day",
         r"des doutes à laisser ses patients derrière, surtout en emmenant son apprenti, et \4 de partir un autre jour"),
        
        (r"second thoughts leaving (.+?) patients behind, especially avec (.+?) aussi bringing (.+?) apprentice, et (.+?) à go another day",
         r"des doutes à laisser ses patients derrière, surtout en emmenant son apprenti, et \4 de partir un autre jour"),
        
        (r"They're stopped avant they leave camp - these warriors are needed elsewhere\. (.+?)'s expedition will have à wait\.",
         r"Ils sont arrêtés avant de quitter le camp - ces guerriers sont nécessaires ailleurs. L'expédition de \1 devra attendre."),
        
        # Corrections générales
        (r"\bet\b", r"et"),  # garder "et" en français
        (r"\bavec\b", r"avec"),  # garder "avec" en français
        (r"\bà\b", r"à"),  # garder "à" en français
        (r"\bpour\b", r"pour"),  # garder "pour" en français
        (r"\bavant\b", r"avant"),  # garder "avant" en français
        
        # Corrections spécifiques aux plantes
        (r"\bgoldenrod\b", r"verge d'or"),
        (r"\bmallow\b", r"mauve"),
    ]
    
    original_text = text
    for pattern, replacement in corrections:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    
    return text

def fix_json_file(file_path):
    """Corrige un fichier JSON en corrigeant les mélanges français-anglais"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        changes_made = 0
        
        def fix_recursive(obj):
            nonlocal changes_made
            if isinstance(obj, dict):
                for key, value in obj.items():
                    if isinstance(value, str):
                        fixed_value = fix_mixed_text(value)
                        if fixed_value != value:
                            obj[key] = fixed_value
                            changes_made += 1
                            print(f"  Corrigé: {key}")
                            print(f"    Avant: {value[:100]}...")
                            print(f"    Après: {fixed_value[:100]}...")
                    else:
                        fix_recursive(value)
            elif isinstance(obj, list):
                for item in obj:
                    fix_recursive(item)
        
        fix_recursive(data)
        
        if changes_made > 0:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"✅ {file_path}: {changes_made} corrections appliquées")
        else:
            print(f"✅ {file_path}: Aucune correction nécessaire")
        
        return changes_made
    
    except Exception as e:
        print(f"❌ Erreur avec {file_path}: {e}")
        return 0

def main():
    """Fonction principale"""
    fr_dir = Path("/Users/eri1led/Perso/clangen/resources/lang/fr")
    
    # Fichiers prioritaires identifiés
    priority_files = [
        "patrols/forest/med/newleaf.json",
        "patrols/plains/med/newleaf.json", 
        "patrols/beach/med/newleaf.json",
        "patrols/mountainous/med/newleaf.json"
    ]
    
    total_changes = 0
    
    print("=== CORRECTION DES FICHIERS PRIORITAIRES ===")
    for file_rel in priority_files:
        file_path = fr_dir / file_rel
        if file_path.exists():
            print(f"\n📝 Traitement de {file_path}")
            changes = fix_json_file(str(file_path))
            total_changes += changes
        else:
            print(f"❌ Fichier non trouvé: {file_path}")
    
    print(f"\n🎯 TOTAL: {total_changes} corrections appliquées aux fichiers prioritaires")
    return total_changes

if __name__ == "__main__":
    main()