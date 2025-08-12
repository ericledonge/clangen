#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour corriger les traductions françaises incomplètes dans ClanGen
"""

import json
import os
import re
from pathlib import Path

class FrenchTranslationFixer:
    def __init__(self):
        # Dictionnaire de traductions courantes
        self.translations = {
            # Verbes courants
            r'\bhas been\b': 'a été',
            r'\bhave been\b': 'ont été',
            r'\bis being\b': 'est en train d\'être',
            r'\bare being\b': 'sont en train d\'être',
            r'\bhas reached\b': 'a atteint',
            r'\bhave reached\b': 'ont atteint',
            r'\bhas become\b': 'est devenu(e)',
            r'\bhave become\b': 'sont devenu(e)s',
            r'\bwill be\b': 'sera',
            r'\bwill become\b': 'deviendra',
            r'\bhas chosen\b': 'a choisi',
            r'\bhave chosen\b': 'ont choisi',
            r'\bis chosen\b': 'est choisi(e)',
            r'\bare chosen\b': 'sont choisis(es)',
            r'\bwelcomes\b': 'accueille',
            r'\bwelcome\b': 'accueillent',
            
            # Expressions communes
            r'\bnew\b': 'nouveau/nouvelle',
            r'\bold\b': 'ancien/ancienne', 
            r'\byoung\b': 'jeune',
            r'\bthe age\b': 'l\'âge de',
            r'\bthe age of\b': 'l\'âge de',
            r'\bsix moons?\b': 'six lunes',
            r'\bsix lunes\b': 'six lunes',
            r'\bas a\b': 'en tant que',
            r'\bwith\b': 'avec',
            r'\band\b': 'et',
            r'\bfor\b': 'pour',
            r'\btheir\b': 'leur',
            r'\bhis\b': 'son',
            r'\bher\b': 'sa',
            r'\bthe\b': 'le/la/les',
            r'\bof\b': 'de',
            r'\bin\b': 'dans',
            r'\bto\b': 'à',
            r'\bfrom\b': 'de',
            r'\bby\b': 'par',
            r'\bmade\b': 'fait(e)',
            r'\bmakes\b': 'fait',
            r'\bmake\b': 'font',
            r'\bhonor\b': 'honorer',
            r'\bhonoring\b': 'honorant',
            r'\bhonoré\b': 'honoré(e)',
            
            # Phrases spécifiques aux cérémonies
            r'nouveau guerrier': 'nouveau guerrier',
            r'nouveau lieutenant': 'nouveau lieutenant', 
            r'nouveau chef': 'nouveau chef',
            r'nouvel apprenti': 'nouvel apprenti',
            r'nouvelle apprentie': 'nouvelle apprentie',
            
            # Corrections spécifiques observées
            r'm_c has reached le age six lunes et has been a fait un apprenti': 
                'm_c a atteint l\'âge de six lunes et a été fait(e) apprenti(e)',
            r'm_c has been chosen as le nouveau deputy':
                'm_c a été choisi(e) comme nouveau lieutenant',
            r'c_n welcomes m_c as a nouveau guerrier, honorer':
                'c_n accueille m_c en tant que nouveau guerrier, honorant',
            r'le Clan has been directionless':
                'le Clan était sans direction',
                
            # Mots de liaison
            r'\bavec (.*) as\b': r'avec \1 comme',
            r'\bet has been\b': 'et a été',
            r'\bet have been\b': 'et ont été',
            r'\bet is\b': 'et est',
            r'\bet are\b': 'et sont',
        }
        
        # Traductions pour des mots isolés dans le contexte
        self.word_replacements = {
            'apprentice': 'apprenti(e)',
            'warrior': 'guerrier',
            'deputy': 'lieutenant', 
            'leader': 'chef',
            'mentor': 'mentor',
            'clan': 'clan',
            'name': 'nom',
            'ceremony': 'cérémonie',
            'honor': 'honneur',
            'approval': 'approbation',
            'choice': 'choix',
            'wisdom': 'sagesse',
            'future': 'futur',
            'hope': 'espoir',
            'immediately': 'immédiatement',
            'travels': 'voyage',
            'nine': 'neuf',
            'lives': 'vies',
            'hailed': 'salué(e)',
        }
    
    def fix_text(self, text):
        """Corrige un texte donné en appliquant les traductions"""
        if not text or not isinstance(text, str):
            return text
            
        fixed_text = text
        
        # Appliquer les traductions d'expressions
        for pattern, replacement in self.translations.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        # Appliquer les remplacements de mots isolés
        for en_word, fr_word in self.word_replacements.items():
            # Remplacer les mots entiers seulement
            pattern = r'\b' + re.escape(en_word) + r'\b'
            fixed_text = re.sub(pattern, fr_word, fixed_text, flags=re.IGNORECASE)
        
        return fixed_text
    
    def fix_json_file(self, file_path):
        """Corrige un fichier JSON donné"""
        print(f"Correction du fichier: {file_path}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Fonction récursive pour corriger tous les textes dans la structure JSON
            def fix_recursive(obj):
                if isinstance(obj, dict):
                    return {key: fix_recursive(value) for key, value in obj.items()}
                elif isinstance(obj, list):
                    return [fix_recursive(item) for item in obj]
                elif isinstance(obj, str):
                    return self.fix_text(obj)
                else:
                    return obj
            
            fixed_data = fix_recursive(data)
            
            # Sauvegarder le fichier corrigé
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(fixed_data, f, ensure_ascii=False, indent=2)
            
            print(f"✓ Fichier corrigé: {file_path}")
            return True
            
        except Exception as e:
            print(f"✗ Erreur lors de la correction de {file_path}: {e}")
            return False
    
    def fix_french_files(self, base_path="resources/lang/fr"):
        """Corrige tous les fichiers JSON français"""
        french_path = Path(base_path)
        if not french_path.exists():
            print(f"Erreur: Le chemin {base_path} n'existe pas")
            return
        
        fixed_count = 0
        total_count = 0
        
        # Parcourir tous les fichiers JSON dans le répertoire français
        for json_file in french_path.rglob("*.json"):
            total_count += 1
            if self.fix_json_file(json_file):
                fixed_count += 1
        
        print(f"\nRésumé: {fixed_count}/{total_count} fichiers traités avec succès")

if __name__ == "__main__":
    fixer = FrenchTranslationFixer()
    fixer.fix_french_files()