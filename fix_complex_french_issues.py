#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Corrections pour les problèmes français complexes restants
"""

import json
import os
import re
from pathlib import Path

class ComplexFrenchFixer:
    def __init__(self):
        # Corrections ultra-avancées pour les problèmes les plus complexes
        self.ultra_patterns = {
            # Patrouilles complexes avec blaireaux et rivières
            r'\bwanders past un vieux blaireau sett overlooking a crook dans a petit rivière alors freezes\b':
                'erre près d\'un vieux terrier de blaireau surplombant un méandre dans une petite rivière puis se fige',
            r'\bThere\'s nouveau odeur ici acrid et sour\b':
                'Il y a une nouvelle odeur ici, âcre et aigre',
            r'\bFeeling ever si/tellement alone sur son solo patrouille (.+) carefully renifle autour le mouth le burrow\b':
                r'Se sentant très seul lors de sa patrouille en solitaire, \1 renifle prudemment autour de l\'entrée du terrier',
            r'\bAprès a peu moments, il realizes que le odeur is relatively faible\b':
                'Après quelques instants, il réalise que l\'odeur est relativement faible',
            r'\bA blaireau was ici non doubt propos il mais il doesn\'t sembler have prise haut residence\b':
                'Un blaireau était ici sans aucun doute mais il ne semble pas avoir élu domicile',
            r'\bceci/cela is important information report retour camp\b':
                'c\'est une information importante à rapporter au camp',
            
            # Focus et cueillette d'herbes - corrections complètes
            r'\bavec le focus le clan (.+), (.+), (.+), (.+), (.+), (.+), (.+), et (.+) were gathered\b':
                r'Grâce à la concentration du clan, \1, \2, \3, \4, \5, \6, \7 et \8 ont été récoltés',
            r'\bavec le focus le clan (.+), (.+), (.+), (.+), (.+), (.+), (.+), (.+), et (.+) were gathered\b':
                r'Grâce à la concentration du clan, \1, \2, \3, \4, \5, \6, \7, \8 et \9 ont été récoltés',
            r'\bavec le focus le clan (.+) were gathered\b':
                r'Grâce à la concentration du clan, \1 ont été récoltés',
            r'\bavec le focus le clan (.+) was gathered\b':
                r'Grâce à la concentration du clan, \1 a été récolté',
            
            # Événements avec herbes et médecine
            r'\bbrings (.+) herbes le médecine tanière pour a (.+)\b':
                r'apporte des herbes à \1 dans la tanière de médecine pour un(e) \2',
            r'\bherbes le médecine tanière\b': 'des herbes dans la tanière de médecine',
            r'\bpour a headache\b': 'pour un mal de tête',
            
            # Noms d'herbes spécifiques en français
            r'\bdaisies\b': 'pâquerettes',
            r'\bmauve\b': 'mauve',
            r'\bgenévrier bunches\b': 'bouquets de genévrier',
            r'\bfagot feuilles sureaus\b': 'fagots de feuilles de sureau',
            r'\bprêle bouquets\b': 'bouquets de prêle',
            r'\bpulmonaire\b': 'pulmonaire',
            r'\bmolène\b': 'molène',
            r'\btanaisie\b': 'tanaisie',
            r'\bromarin bouquets\b': 'bouquets de romarin',
            r'\bséneçon\b': 'séneçon',
            r'\bail sauvage\b': 'ail sauvage',
            r'\bfagots feuilles chêne\b': 'fagots de feuilles de chêne',
            r'\bthym fagots\b': 'fagots de thym',
            r'\bframboise grappes\b': 'grappes de framboises',
            
            # Termes géographiques et de nature
            r'\bblaireau sett\b': 'terrier de blaireau',
            r'\boverlooking a crook dans a petit rivière\b': 'surplombant un méandre dans une petite rivière',
            r'\bnouveau odeur\b': 'nouvelle odeur',
            r'\bacrid et sour\b': 'âcre et aigre',
            r'\bever si/tellement alone\b': 'très seul',
            r'\bsolo patrouille\b': 'patrouille en solitaire',
            r'\brenifle autour le mouth le burrow\b': 'renifle autour de l\'entrée du terrier',
            r'\ba peu moments\b': 'quelques instants',
            r'\brealizesrealize que\b': 'réalise que',
            r'\bodeur is relatively faible\b': 'odeur est relativement faible',
            r'\bnon doubt propos il\b': 'sans aucun doute',
            r'\bprise haut residence\b': 'élu domicile',
            r'\bimportant information report retour\b': 'information importante à rapporter au',
            
            # Compétences manquées dans la passe précédente
            r'\bspeaking\b': 'éloquence',
            r'\bcaretaking\b': 'soins',
            r'\bcareful\b': 'prudent',
        }
        
        # Corrections de structure de phrase
        self.sentence_fixes = {
            # Restructuration complète des phrases problématiques
            'wanders past': 'erre près de',
            'overlooking': 'surplombant',
            'alors freezes': 'puis se fige',
            'There\'s': 'Il y a',
            'Feeling ever': 'Se sentant très',
            'carefully renifle': 'renifle prudemment',
            'Après a': 'Après',
            'realizes que': 'réalise que',
            'A blaireau was': 'Un blaireau était',
            'doesn\'t sembler': 'ne semble pas',
            'have prise': 'avoir élu',
            'ceci/cela is': 'c\'est une',
            'information report': 'information à rapporter',
            'retour camp': 'au camp',
        }

    def fix_text_ultra(self, text):
        """Applique les corrections ultra-avancées"""
        if not text or not isinstance(text, str):
            return text
            
        fixed_text = text
        
        # Appliquer d'abord les corrections de patterns ultra-complexes
        for pattern, replacement in self.ultra_patterns.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        # Puis les corrections de structure de phrase
        for old_phrase, new_phrase in self.sentence_fixes.items():
            pattern = r'\b' + re.escape(old_phrase) + r'\b'
            fixed_text = re.sub(pattern, new_phrase, fixed_text, flags=re.IGNORECASE)
        
        return fixed_text

    def fix_focus_files(self):
        """Corrige spécifiquement les fichiers avec des problèmes de focus et d'herbes"""
        # Fichiers spécifiques à vérifier
        focus_files = [
            "resources/lang/fr/hardcoded.fr.json",
            "resources/lang/fr/screens/events.fr.json",
        ]
        
        # Tous les fichiers de patrouilles
        patrol_path = Path("resources/lang/fr/patrols")
        if patrol_path.exists():
            for patrol_file in patrol_path.rglob("*.json"):
                focus_files.append(str(patrol_file))
        
        # Tous les fichiers d'événements
        events_path = Path("resources/lang/fr/events")
        if events_path.exists():
            for event_file in events_path.rglob("*.json"):
                focus_files.append(str(event_file))
        
        fixed_count = 0
        
        print("🌿 Correction des problèmes de focus et d'herbes...")
        
        for file_path in focus_files:
            if not os.path.exists(file_path):
                continue
                
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Fonction récursive pour corriger tout
                def fix_recursive(obj):
                    if isinstance(obj, dict):
                        return {key: fix_recursive(value) for key, value in obj.items()}
                    elif isinstance(obj, list):
                        return [fix_recursive(item) for item in obj]
                    elif isinstance(obj, str):
                        return self.fix_text_ultra(obj)
                    else:
                        return obj
                
                fixed_data = fix_recursive(data)
                
                # Sauvegarder
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(fixed_data, f, ensure_ascii=False, indent=2)
                
                print(f"✓ {file_path}")
                fixed_count += 1
                
            except Exception as e:
                print(f"✗ Erreur avec {file_path}: {e}")
        
        print(f"\n🎉 Corrections complexes terminées: {fixed_count} fichiers traités")

if __name__ == "__main__":
    fixer = ComplexFrenchFixer()
    fixer.fix_focus_files()