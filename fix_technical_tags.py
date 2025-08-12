#!/usr/bin/env python3
"""
Script pour corriger les tags techniques qui ont été traduits par erreur.
Les tags techniques doivent rester en anglais pour que le code fonctionne.
"""

import json
import os
from pathlib import Path

# Tags techniques qui doivent être en anglais
TAG_CORRECTIONS = {
    # Relations
    '"compagnons"': '"mates"',
    '"parent"': '"parent"',  # OK en anglais
    '"enfant"': '"child"',
    '"frère_sœur"': '"sibling"',
    
    # Rangs - dans les listes/tags seulement
    '"apprenti"': '"apprentice"',
    '"guerrier"': '"warrior"',
    '"guérisseur"': '"medicine cat"',
    '"chef"': '"leader"',
    '"lieutenant"': '"deputy"',
    '"ancien"': '"elder"',
    '"chaton"': '"kitten"',
    
    # Status techniques
    '"nouveau-né"': '"newborn"',
    '"exilé"': '"exiled"',
    '"solitaire"': '"loner"',
    '"vagabond"': '"rogue"',
    '"chat domestique"': '"kittypet"',
}

def fix_technical_tags_in_file(file_path):
    """Corrige les tags techniques dans un fichier JSON"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Appliquer les corrections
        for french_tag, english_tag in TAG_CORRECTIONS.items():
            # Seulement corriger dans les contextes de tags/listes
            # Éviter de corriger le texte narratif
            if french_tag in content:
                # Vérifier si c'est dans un contexte de tag (entre crochets ou après certains champs)
                lines = content.split('\n')
                corrected_lines = []
                
                for line in lines:
                    # Corriger seulement dans les listes de tags ou certains champs spécifiques
                    if (('[' in line and ']' in line and french_tag in line) or
                        ('"relationship_status":' in line and french_tag in line) or
                        ('"cats_from":' in line and french_tag in line) or
                        ('"cats_to":' in line and french_tag in line) or
                        ('"status":' in line and french_tag in line)):
                        line = line.replace(french_tag, english_tag)
                    corrected_lines.append(line)
                
                content = '\n'.join(corrected_lines)
        
        # Sauvegarder si modifié
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
            
    except Exception as e:
        print(f"Erreur avec {file_path}: {e}")
        return False
    
    return False

def main():
    """Fonction principale"""
    fr_lang_dir = Path("/Users/eri1led/Perso/clangen/resources/lang/fr")
    
    files_fixed = 0
    total_files = 0
    
    # Parcourir tous les fichiers JSON
    for json_file in fr_lang_dir.rglob("*.json"):
        total_files += 1
        if fix_technical_tags_in_file(json_file):
            files_fixed += 1
            print(f"Corrigé: {json_file}")
    
    print(f"\n=== RÉSUMÉ ===")
    print(f"Fichiers traités: {total_files}")
    print(f"Fichiers corrigés: {files_fixed}")

if __name__ == "__main__":
    main()