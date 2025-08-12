#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Corrections finales pour les problèmes français restants
"""

import json
import os
import re
from pathlib import Path

class FinalFrenchFixer:
    def __init__(self):
        # Corrections spécifiques pour les événements
        self.event_patterns = {
            # Maladie/conditions
            r'\bcontracté running nez\b': 'a contracté un nez qui coule',
            r'\brests son muzzle sur (.+)\'s tête et declares lui be a plein guerrier (.+), honorer son (.+)\b': 
                r'pose son museau sur la tête de \1 et le/la déclare guerrier(ère) à part entière de \2, honorant son \3',
            r'\b(.+)\'s (.+) a disparu\b': r'Le/La \2 de \1 a disparu',
            r'\btoux jaune\b': 'toux jaune',
            r'\bplein guerrier\b': 'guerrier(ère) à part entière',
            
            # Corrections pour les patrouilles
            r'\bAs La patrouille voyage la territoire\b': 'Alors que la patrouille parcourt le territoire',
            r'\bils/elles venir upon un\(e\) strange metal forêt\b': 'ils tombent sur une étrange forêt de métal',
            r'\bque le/la/les Twolegs avoir built\b': 'que les Bipèdes ont construite',
            r'\bSmooth, white arbre trunks rise haut dans le/la/les ciel\b': 'Des troncs d\'arbres blancs et lisses s\'élèvent haut dans le ciel',
            r'\bcompletely bare apart le/la/les très top\b': 'complètement nus sauf au sommet',
            r'\boù three massive branches grow outwards et spin dans lent\(e\) circles\b': 'où trois branches massives poussent vers l\'extérieur et tournent en cercles lents',
            r'\bun\(e\) bas hum permeates le/la/les air\b': 'un bourdonnement bas imprègne l\'air',
            r'\bLa patrouille bouge parmi le/la/les white trunks\b': 'La patrouille se déplace parmi les troncs blancs',
            r'\bchecking le/la/les sol underneath eux/elles\b': 'vérifiant le sol en dessous d\'eux',
            r'\bparfois, mort\(e\) oiseaus peut be a trouvé scattered propos dans ceci/cela area\b': 'parfois, des oiseaux morts peuvent être trouvés éparpillés dans cette zone',
            r'\bet, si ne\.\.\. pas yet rotten, faire pour acceptable gibier\b': 'et, s\'ils ne sont pas encore pourris, font un gibier acceptable',
            r'\bils/elles trouver un\(e\) peu carcasses worth prendre\b': 'ils trouvent quelques carcasses qui valent la peine d\'être prises',
            
            # Formations et activités
            r'\best en en dehors doing quelques solo formation\b': 'est dehors en train de faire de l\'entraînement solo',
            r'\bquand il suddenly spots another chat autour de son age\b': 'quand il aperçoit soudain un autre chat de son âge',
            
            # États et descriptions
            r'\bA obtenu caught dans un sudden downpour et Est ne\.\.\. pas heureux propos il\b': 
                'A été pris dans une averse soudaine et n\'est pas content à ce sujet',
            r'\bEst making nouveau nests\b': 'Fait de nouveaux nids',
            
            # Interface utilisateur
            r'\bFocus Actuel : %\{nom\}\b': 'Concentration actuelle : %{nom}',
            r'\bchef patrouille : %\{chef\}\b': 'chef de patrouille : %{chef}',
            r'\bmembres patrouille : Aucun\b': 'membres de patrouille : Aucun',
            r'\bcompétences patrouille : advising, campkeeping\b': 'compétences de patrouille : conseil, entretien du camp',
            r'\btraits patrouille : compassionate\b': 'traits de patrouille : compatissant',
        }
        
        # Corrections de termes spécifiques
        self.term_fixes = {
            'running nez': 'nez qui coule',
            'toux jaune': 'toux jaune',
            'plein guerrier': 'guerrier(ère) à part entière',
            'ScaleClan': 'Clan des Écailles',
            'declares lui be': 'le/la déclare être',
            'honorer son wit': 'honorant son esprit vif',
            'honorer son spirit': 'honorant son esprit',
            'honorer son logic': 'honorant sa logique',
            'advising': 'conseil',
            'campkeeping': 'entretien du camp',
            'compassionate': 'compatissant',
            'en en dehors': 'en dehors',
            'quelques solo formation': 'de l\'entraînement solo',
            'spots another chat': 'aperçoit un autre chat',
            'autour de son age': 'de son âge',
        }

    def fix_text_advanced(self, text):
        """Applique les corrections avancées"""
        if not text or not isinstance(text, str):
            return text
            
        fixed_text = text
        
        # Appliquer les corrections de patterns
        for pattern, replacement in self.event_patterns.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        # Appliquer les corrections de termes
        for old_term, new_term in self.term_fixes.items():
            pattern = r'\b' + re.escape(old_term) + r'\b'
            fixed_text = re.sub(pattern, new_term, fixed_text, flags=re.IGNORECASE)
        
        return fixed_text

    def fix_specific_files(self):
        """Corrige les fichiers spécifiques avec des problèmes identifiés"""
        files_to_fix = [
            "resources/lang/fr/hardcoded.fr.json",
            "resources/lang/fr/events/relationship_events/normal_interactions/romance/increase.json",
            "resources/lang/fr/screens/events.fr.json",
            "resources/lang/fr/screens/patrol.fr.json",
            "resources/lang/fr/screens/warrior_den.fr.json",
            "resources/lang/fr/screens/list.fr.json",
        ]
        
        # Parcourir aussi tous les fichiers de patrouilles
        patrol_path = Path("resources/lang/fr/patrols")
        if patrol_path.exists():
            for patrol_file in patrol_path.rglob("*.json"):
                files_to_fix.append(str(patrol_file))
        
        # Parcourir tous les fichiers d'événements
        events_path = Path("resources/lang/fr/events")
        if events_path.exists():
            for event_file in events_path.rglob("*.json"):
                files_to_fix.append(str(event_file))
        
        fixed_count = 0
        
        for file_path in files_to_fix:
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
                        return self.fix_text_advanced(obj)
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
        
        print(f"\n🎉 Corrections finales terminées: {fixed_count} fichiers traités")

if __name__ == "__main__":
    fixer = FinalFrenchFixer()
    fixer.fix_specific_files()