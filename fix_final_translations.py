#!/usr/bin/env python3
"""
Script de correction finale massive pour éliminer tous les mélanges anglais-français.
"""

import json
import os
import re
from pathlib import Path

# Patterns de mélange fréquents à corriger
TRANSLATION_FIXES = [
    # Prépositions et conjonctions mélangées
    (r' à ([a-z])', r' \1'),  # "à gather" → "gather" puis sera traduit
    (r' et ([A-Z])', r' and \1'),  # temporaire pour cohérence
    (r' pour ([a-z])', r' for \1'),  # temporaire 
    (r' de ([a-z])', r' \1'),  # "de safety" → "safety"
    
    # Mots anglais courants dans du texte français
    (r'\bhas brought\b', 'a apporté'),
    (r'\bheads out\b', 'se dirige'),
    (r'\bfresh goldenrod\b', 'du verge d\'or frais'),
    (r'\bfor the stores\b', 'pour les réserves'),
    (r'\bgather\b', 'rassembler'),
    (r'\bcommence haut\b', 'commence en haut'),
    (r'\bpour safety\b', 'pour la sécurité'),
    (r'\ben fait\b', 'en réalité'),
    
    # Structures grammaticales mixtes
    (r'Newleaf has brought nouveau', 'La saison des nouvelles feuilles a apporté une nouvelle'),
    (r'nouvelle life à', 'vie à'),
    (r'territory, et', 'territoire, et'),
    
    # Autres patterns courants
    (r'\bnouveau/nouvelle life\b', 'nouvelle vie'),
    (r'\bScaleClan\'s territory\b', 'le territoire de ScaleClan'),
    
    # Mots anglais dans contexte français
    (r'\bstores\b', 'réserves'),
    (r'\bsafety\b', 'sécurité'),
    (r'\bterritory\b', 'territoire'),
    (r'\blife\b', 'vie'),
    (r'\bfresh\b', 'frais'),
]

def fix_mixed_text(text):
    """Corrige le texte avec des patterns mixtes anglais-français"""
    for pattern, replacement in TRANSLATION_FIXES:
        text = re.sub(pattern, replacement, text)
    return text

def process_file(file_path):
    """Traite un fichier JSON pour corriger les mélanges"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Appliquer les corrections de texte
        content = fix_mixed_text(content)
        
        # Vérifier si le contenu a changé
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
            
    except Exception as e:
        print(f"Erreur avec {file_path}: {e}")
        return False
    
    return False

def scan_for_english_patterns(file_path):
    """Scanne un fichier pour des patterns anglais"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        english_patterns = [
            r'\b(has|have|had|will|would|could|should)\b',
            r'\b(the|a|an|and|or|but|for|to|of|in|on|at|by|with)\s+[a-z]',
            r'\b(gather|store|safety|territory|life|fresh|commence)\b',
            r'[a-z]+\s+(à|et|pour|de)\s+[a-z]+'
        ]
        
        found_issues = []
        for pattern in english_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            if matches:
                found_issues.extend(matches)
        
        return found_issues
        
    except Exception:
        return []

def main():
    """Fonction principale"""
    fr_lang_dir = Path("/Users/eri1led/Perso/clangen/resources/lang/fr")
    
    files_processed = 0
    files_fixed = 0
    total_issues = 0
    
    print("=== CORRECTION FINALE MASSIVE ===")
    
    # Phase 1 : Corrections
    for json_file in fr_lang_dir.rglob("*.json"):
        if json_file.is_file():
            files_processed += 1
            if process_file(json_file):
                files_fixed += 1
                print(f"Corrigé: {json_file.name}")
    
    print(f"\n=== PHASE 1 TERMINÉE ===")
    print(f"Fichiers traités: {files_processed}")
    print(f"Fichiers corrigés: {files_fixed}")
    
    # Phase 2 : Vérification finale
    print(f"\n=== PHASE 2 : VÉRIFICATION ===")
    problematic_files = []
    
    for json_file in fr_lang_dir.rglob("*.json"):
        if json_file.is_file():
            issues = scan_for_english_patterns(json_file)
            if issues:
                problematic_files.append((json_file, issues))
                total_issues += len(issues)
    
    print(f"\nFichiers avec problèmes restants: {len(problematic_files)}")
    print(f"Total de problèmes détectés: {total_issues}")
    
    if problematic_files:
        print(f"\nTop 10 des fichiers problématiques:")
        for file_path, issues in problematic_files[:10]:
            print(f"- {file_path.name}: {len(issues)} problèmes")
    
    print(f"\n=== RÉSUMÉ FINAL ===")
    if total_issues == 0:
        print("🎉 SUCCÈS TOTAL ! Aucun problème détecté.")
    else:
        print(f"⚠️  {total_issues} problèmes restent à corriger manuellement.")

if __name__ == "__main__":
    main()