#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Corrections avancées pour les problèmes français restants
"""

import json
import os
import re
from pathlib import Path

class AdvancedFrenchFixer:
    def __init__(self):
        # Corrections avancées pour les événements et cérémonies
        self.advanced_patterns = {
            # Cérémonies et événements
            r'\bcalls le clan a meeting et declares (.+) be a guerrier\b': 
                r'convoque le clan en réunion et déclare que \1 devient guerrier',
            r'\bIl is maintenant appelé (.+) et is celebrated pour son (.+)\b': 
                r'Il s\'appelle maintenant \1 et est célébré pour sa/son \2',
            r'\brealized ce il was trop harsh dans son judgement (.+)\b': 
                r'a réalisé qu\'il était trop sévère dans son jugement de \1',
            r'\boverhears (.+) dispelling a false rumor propos a Clanmate\b': 
                r'entend \1 dissiper une fausse rumeur à propos d\'un membre du clan',
            r'\bet (.+) avait a agréable talk, pendant que manger\b': 
                r'et \1 ont eu une conversation agréable en mangeant',
            
            # Patrouilles et entraînement
            r'\bAs il heads en dehors work sur son compétences (.+) thinks propos le rêve il avait dernier nuit\b': 
                r'Alors qu\'il sort pour travailler sur ses compétences, \1 pense au rêve qu\'il a eu la nuit dernière',
            r'\bWas il sent par StarClan\?\b': 'Était-ce envoyé par le Clan des Étoiles ?',
            r'\bIl definitely distracts lui de son formation\b': 'Cela le distrait définitivement de son entraînement',
            r'\buses le temps par lui-même mettre son pensées dans order\b': 
                'utilise ce temps seul pour mettre ses pensées en ordre',
            r'\bIl was a sign de son ancêtres\b': 'C\'était un signe de ses ancêtres',
            r'\bMaintenant il needs figure en dehors quoi faire suivant\b': 
                'Maintenant, il doit déterminer quoi faire ensuite',
            
            # Compétences et traits
            r'\bspeaking, caretaking\b': 'éloquence, soins',
            r'\bcareful\b': 'prudent',
            r'\bprudence\b': 'prudence',
            
            # Corrections diverses
            r'\bmaintenant appelé\b': 'maintenant appelé',
            r'\bis celebrated pour\b': 'est célébré pour',
            r'\btrop harsh dans\b': 'trop sévère dans',
            r'\bjudgement\b': 'jugement',
            r'\bdispelling a false rumor\b': 'dissipant une fausse rumeur',
            r'\bpropos a Clanmate\b': 'à propos d\'un membre du clan',
            r'\bavait a agréable talk\b': 'ont eu une conversation agréable',
            r'\bpendant que manger\b': 'en mangeant',
            r'\bheads en dehors work\b': 'sort pour travailler',
            r'\bson compétences\b': 'ses compétences',
            r'\bthinks propos le rêve\b': 'pense au rêve',
            r'\bdernier nuit\b': 'la nuit dernière',
            r'\bsent par StarClan\b': 'envoyé par le Clan des Étoiles',
            r'\bdistracts lui de\b': 'le distrait de',
            r'\bson formation\b': 'son entraînement',
            r'\bpar lui-même\b': 'seul',
            r'\bmettre son pensées dans order\b': 'mettre ses pensées en ordre',
            r'\bsign de son ancêtres\b': 'signe de ses ancêtres',
            r'\bneeds figure en dehors\b': 'doit déterminer',
            r'\bquoi faire suivant\b': 'quoi faire ensuite',
        }
        
        # Corrections pour l'interface utilisateur
        self.ui_patterns = {
            r'\bFocus Actuel : %\{nom\}\b': 'Concentration actuelle : %{nom}',
            r'\bchef patrouille : %\{chef\}\b': 'chef de patrouille : %{chef}',
            r'\bmembres patrouille : Aucun\b': 'membres de patrouille : Aucun',
            r'\bcompétences patrouille : (.+)\b': r'compétences de patrouille : \1',
            r'\btraits patrouille : (.+)\b': r'traits de patrouille : \1',
        }
        
        # Corrections de compétences spécifiques
        self.skill_translations = {
            'speaking': 'éloquence',
            'caretaking': 'soins',
            'careful': 'prudent',
            'prudence': 'prudence',
            'advising': 'conseil',
            'campkeeping': 'entretien du camp',
            'compassionate': 'compatissant',
            'hunting': 'chasse',
            'fighting': 'combat',
            'tracking': 'pistage',
            'healing': 'guérison',
            'climbing': 'escalade',
            'swimming': 'nage',
            'tunneling': 'creusement',
            'story': 'récit',
            'lore': 'tradition',
            'prophecy': 'prophétie',
            'omens': 'présages',
        }

    def fix_text_advanced(self, text):
        """Applique les corrections avancées"""
        if not text or not isinstance(text, str):
            return text
            
        fixed_text = text
        
        # Appliquer les corrections de patterns avancés
        for pattern, replacement in self.advanced_patterns.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        # Appliquer les corrections d'interface
        for pattern, replacement in self.ui_patterns.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        # Appliquer les corrections de compétences
        for en_skill, fr_skill in self.skill_translations.items():
            pattern = r'\b' + re.escape(en_skill) + r'\b'
            fixed_text = re.sub(pattern, fr_skill, fixed_text, flags=re.IGNORECASE)
        
        return fixed_text

    def fix_all_files(self):
        """Corrige tous les fichiers français avec les corrections avancées"""
        french_path = Path("resources/lang/fr")
        if not french_path.exists():
            print("Répertoire français non trouvé!")
            return
            
        fixed_count = 0
        total_count = 0
        
        print("🔧 Corrections avancées en cours...")
        
        # Parcourir TOUS les fichiers JSON français
        for json_file in french_path.rglob("*.json"):
            total_count += 1
            
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Fonction récursive pour tout corriger
                def fix_all_recursive(obj):
                    if isinstance(obj, dict):
                        return {key: fix_all_recursive(value) for key, value in obj.items()}
                    elif isinstance(obj, list):
                        return [fix_all_recursive(item) for item in obj]
                    elif isinstance(obj, str):
                        return self.fix_text_advanced(obj)
                    else:
                        return obj
                
                fixed_data = fix_all_recursive(data)
                
                # Sauvegarder
                with open(json_file, 'w', encoding='utf-8') as f:
                    json.dump(fixed_data, f, ensure_ascii=False, indent=2)
                
                print(f"✓ {json_file.relative_to(french_path)}")
                fixed_count += 1
                
            except Exception as e:
                print(f"✗ Erreur avec {json_file}: {e}")
        
        print(f"\n🎉 Corrections avancées terminées: {fixed_count}/{total_count} fichiers traités")

if __name__ == "__main__":
    fixer = AdvancedFrenchFixer()
    fixer.fix_all_files()