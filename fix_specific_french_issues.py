#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour corriger des problèmes spécifiques dans les traductions françaises
"""

import json
import os
import re
from pathlib import Path

class SpecificFrenchFixer:
    def __init__(self):
        # Corrections spécifiques pour les problèmes les plus courants
        self.specific_corrections = {
            # Corrections pour les textes mélangés encore visibles
            r'm_c a atteint l\'âge six lunes et a été fait\(e\) apprenti\(e\)': 
                'm_c a atteint l\'âge de six lunes et a été fait(e) apprenti(e)',
            r'm_c a atteint le age de six lunes': 
                'm_c a atteint l\'âge de six lunes',
            r'avec \(mentor\) comme \{PRONOUN\/m_c\/poss\} mentor':
                'avec (mentor) comme {PRONOUN/m_c/poss} mentor',
            r'c_n accueille m_c en tant que nouveau guerrier, honorer':
                'c_n accueille m_c en tant que nouveau guerrier, honorant',
                
            # Problèmes avec les patrouilles - mélange de langues persistant  
            r'\b(chef|chef de) patrouille\b': 'chef de patrouille',
            r'\bmembres patrouille\b': 'membres de patrouille',
            r'\bcompétences patrouille\b': 'compétences de patrouille',
            r'\btraits patrouille\b': 'traits de patrouille',
            
            # Corrections pour des expressions courantes mal traduites
            r'\bremaque que\b': 'remarque que',
            r'\bguérisseur/guérisseuse den\b': 'tanière du guérisseur',
            r'\bdens\b': 'tanière',
            r'\bden is\b': 'tanière est',
            r'\bden\b': 'tanière',
            r'\bguérisseur den\b': 'tanière du guérisseur',
            r'\bmed den\b': 'tanière du guérisseur',
            r'\bmed cat den\b': 'tanière du guérisseur',
            
            # Corrections pour les constructions grammaticales
            r'\bil needs\b': 'il faut',
            r'\baller et\b': 'aller',
            r'\bcueillir quelques plus\b': 'cueillir plus',
            r'\bet il takes\b': 'et il prend',
            r'\bun guerrier avec lui help\b': 'un guerrier avec lui pour l\'aider',
            r'\btakes a guerrier avec lui help\b': 'prend un guerrier avec lui pour l\'aider',
            
            # Corrections pour les cérémonies
            r'\btouche le nez avec\b': 'touche le museau avec',
            r'\btouche nez avec\b': 'touche le museau avec',
            r'\besquoi il\'ll be\b': 'espère qu\'il sera',
            r'\bhopes ce il\'ll be\b': 'espère qu\'il sera',
            r'\bun frais mentor\b': 'un bon mentor',
            r'\bce ne veut pas assign\b': 'qui ne veut pas assigner',
            r'\bboring tasks\b': 'tâches ennuyeuses',
            r'\bAssemblée moss\b': 'ramasser de la mousse',
            r'\btick devoir\b': 'enlever les tiques',
            
            # Plus de corrections grammaticales
            r'\bsits dans le crowd\b': 'est assis dans la foule',
            r'\bpoitrine puffed dehors dans fierté\b': 'poitrine gonflée de fierté',
            r'\bil watches\b': 'il regarde',
            r'\bbe nommé\b': 'être nommé',
            r'\bet honored pour son travail acharné\b': 'et honoré pour son travail acharné',
            r'\bil considers lui-même lucky\b': 'il se considère chanceux',
            r'\bentraîner such un amazing jeune chat\b': 'entraîner un si formidable jeune chat',
            r'\blooks forward seeing le guerrier il becomes\b': 'a hâte de voir le guerrier qu\'il deviendra',
            
            # Corrections pour le vocabulaire technique
            r'\badvising, climbing, running\b': 'conseil, escalade, course',
            r'\bfierce, nervous\b': 'féroce, nerveux',
            r'\badvising\b': 'conseil',
            r'\bclimbing\b': 'escalade',  
            r'\brunning\b': 'course',
            r'\bfierce\b': 'féroce',
            r'\bnervous\b': 'nerveux',
            
            # Améliorations pour le vocabulaire général
            r'\ble moss dans le\b': 'la mousse dans la',
            r'\bis getting vieux\b': 'devient vieille',
            r'\bBeaucoup de traductions sont encore incompletes\b': 'Beaucoup de traductions sont encore incomplètes',
            r'\bIl y a du melange francais et anglais\b': 'Il y a un mélange de français et d\'anglais',
            r'\breflechi profondement\b': 'réfléchi profondément',
            r'\bfait une traduction systematique\b': 'fait une traduction systématique',
            r'\bde tous les textes\b': 'de tous les textes',
        }
        
        # Corrections pour des mots isolés courants
        self.word_fixes = {
            'hopes': 'espère',
            'help': 'aide',
            'avec': 'avec',
            'crowd': 'foule',
            'watches': 'regarde',
            'honored': 'honoré',
            'considers': 'considère',
            'lucky': 'chanceux',
            'amazing': 'formidable',
            'becomes': 'devient',
            'getting': 'devenant',
            'old': 'vieille',
            'needs': 'faut',
            'pick': 'cueillir',
            'some': 'un peu de',
            'more': 'plus',
            'warrior': 'guerrier',
            'help': 'aider',
        }
    
    def fix_text(self, text):
        """Corrige un texte avec les corrections spécifiques"""
        if not text or not isinstance(text, str):
            return text
            
        fixed_text = text
        
        # Appliquer les corrections spécifiques d'abord
        for pattern, replacement in self.specific_corrections.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        # Puis les corrections de mots isolés
        for en_word, fr_word in self.word_fixes.items():
            pattern = r'\b' + re.escape(en_word) + r'\b'
            fixed_text = re.sub(pattern, fr_word, fixed_text, flags=re.IGNORECASE)
        
        return fixed_text
    
    def fix_json_file(self, file_path):
        """Corrige un fichier JSON donné avec les corrections spécifiques"""
        print(f"Correction spécifique du fichier: {file_path}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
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
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(fixed_data, f, ensure_ascii=False, indent=2)
            
            print(f"✓ Fichier corrigé spécifiquement: {file_path}")
            return True
            
        except Exception as e:
            print(f"✗ Erreur lors de la correction spécifique de {file_path}: {e}")
            return False
    
    def fix_ceremony_files(self):
        """Corrige spécifiquement les fichiers de cérémonies"""
        ceremony_file = Path("resources/lang/fr/events/ceremonies/ceremony-master.json")
        if ceremony_file.exists():
            self.fix_json_file(ceremony_file)
        
        hardcoded_file = Path("resources/lang/fr/hardcoded.fr.json")
        if hardcoded_file.exists():
            self.fix_json_file(hardcoded_file)

if __name__ == "__main__":
    fixer = SpecificFrenchFixer()
    fixer.fix_ceremony_files()