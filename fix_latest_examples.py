#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Correction des derniers exemples spécifiques de texte mélangé
"""

import json
import os
import re
from pathlib import Path

class LatestExamplesFixer:
    def __init__(self):
        # Corrections pour les derniers exemples fournis
        self.latest_fixes = {
            # Événements de cérémonie et mentorat
            r'\bcalls a meeting\b': 'convoque une réunion',
            r'\bIl has been watching (.+) pour a pendant que maintenant et has décidé mentor lui personally\b':
                r'Il observe \1 depuis un moment maintenant et a décidé de le mentorer personnellement',
            r'\b(.+)\'s yeux shine avec fierté\b': r'Les yeux de \1 brillent de fierté',
            r'\byeux shine avec fierté\b': 'yeux brillent de fierté',
            
            # Interactions sociales
            r'\bbumps heads avec (.+) reassuringly\b': r'donne un coup de tête rassurant à \1',
            r'\badmits il really admires (.+)\'s recent efforts\b': r'admet qu\'il admire vraiment les efforts récents de \1',
            r'\benjoys le temps avec (.+) et estime secure\b': r'apprécie le temps passé avec \1 et se sent en sécurité',
            
            # Patrouilles
            r'\bheads en dehors dans le grasslands alone\b': 'sort seul dans les prairies',
            r'\bwanting faire a quick check sur le frontière\b': 'voulant faire une vérification rapide de la frontière',
            
            # Compétences encore en anglais
            r'\bspeaking, caretaking\b': 'éloquence, soins',
            r'\bcareful\b': 'prudent',
            
            # Patterns généraux pour les structures récurrentes
            r'\bhas been watching (.+) pour a pendant que maintenant\b': r'observe \1 depuis un moment maintenant',
            r'\bhas décidé mentor (.+) personally\b': r'a décidé de mentorer \1 personnellement',
            r'\bshine avec fierté\b': 'brillent de fierté',
            r'\bbumps heads avec (.+)\b': r'donne un coup de tête à \1',
            r'\breassuringly\b': 'de façon rassurante',
            r'\badmits il really admires\b': 'admet qu\'il admire vraiment',
            r'\brecent efforts\b': 'efforts récents',
            r'\benjoys le temps avec\b': 'apprécie le temps passé avec',
            r'\bestime secure\b': 'se sent en sécurité',
            r'\bheads en dehors dans\b': 'sort dans',
            r'\balone, wanting faire\b': 'seul, voulant faire',
            r'\bquick check sur\b': 'vérification rapide de',
            
            # Corrections de mots individuels
            r'\bcalls\b': 'convoque',
            r'\bmeeting\b': 'réunion',
            r'\bwatching\b': 'observe',
            r'\bpour a pendant que\b': 'depuis un moment',
            r'\bmaintenant\b': 'maintenant',
            r'\bdécidé\b': 'décidé de',
            r'\bmentor\b': 'mentorer',
            r'\bpersonally\b': 'personnellement',
            r'\bshine\b': 'brillent',
            r'\bfierté\b': 'fierté',
            r'\bbumps\b': 'donne un coup de',
            r'\bheads\b': 'tête',
            r'\breassuringly\b': 'de façon rassurante',
            r'\badmits\b': 'admet',
            r'\breally\b': 'vraiment',
            r'\badmires\b': 'admire',
            r'\brecent\b': 'récents',
            r'\befforts\b': 'efforts',
            r'\benjoys\b': 'apprécie',
            r'\bsecure\b': 'en sécurité',
            r'\balone\b': 'seul',
            r'\bwanting\b': 'voulant',
            r'\bcheck\b': 'vérification',
            r'\bfrontière\b': 'frontière',
            r'\bgrasslands\b': 'prairies',
        }

    def fix_text_latest(self, text):
        """Applique les corrections pour les derniers exemples"""
        if not text or not isinstance(text, str):
            return text
            
        fixed_text = text
        
        # Appliquer toutes les corrections pour les derniers exemples
        for pattern, replacement in self.latest_fixes.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        return fixed_text

    def fix_all_french_files_final(self):
        """Correction finale de tous les fichiers français"""
        french_path = Path("resources/lang/fr")
        if not french_path.exists():
            print("❌ Répertoire français non trouvé!")
            return
            
        fixed_count = 0
        changes_made = []
        
        print("🔧 Correction finale de tous les fichiers français...")
        print("=" * 60)
        
        # Parcourir TOUS les fichiers JSON français
        for json_file in french_path.rglob("*.json"):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                original_data = json.dumps(data, ensure_ascii=False, indent=2)
                
                # Fonction récursive pour tout corriger
                def fix_all_recursive(obj):
                    if isinstance(obj, dict):
                        return {key: fix_all_recursive(value) for key, value in obj.items()}
                    elif isinstance(obj, list):
                        return [fix_all_recursive(item) for item in obj]
                    elif isinstance(obj, str):
                        fixed = self.fix_text_latest(obj)
                        if fixed != obj:
                            changes_made.append((json_file.name, obj[:80], fixed[:80]))
                        return fixed
                    else:
                        return obj
                
                fixed_data = fix_all_recursive(data)
                new_data = json.dumps(fixed_data, ensure_ascii=False, indent=2)
                
                # Sauvegarder si des changements ont été faits
                if new_data != original_data:
                    with open(json_file, 'w', encoding='utf-8') as f:
                        json.dump(fixed_data, f, ensure_ascii=False, indent=2)
                    
                    print(f"✓ {json_file.relative_to(french_path)}")
                    fixed_count += 1
                
            except Exception as e:
                print(f"✗ Erreur avec {json_file}: {e}")
        
        print(f"\n📋 CHANGEMENTS APPLIQUÉS (exemples):")
        print("=" * 60)
        for file_name, before, after in changes_made[:15]:  # Afficher les 15 premiers
            print(f"📁 {file_name}")
            print(f"   ❌ '{before}...'")
            print(f"   ✅ '{after}...'\n")
        
        if len(changes_made) > 15:
            print(f"... et {len(changes_made) - 15} autres changements")
        
        print(f"\n🎉 RÉSULTATS FINAUX:")
        print("=" * 60)
        print(f"📁 Fichiers modifiés: {fixed_count}")
        print(f"🔧 Changements totaux: {len(changes_made)}")
        
        return len(changes_made) > 0

if __name__ == "__main__":
    fixer = LatestExamplesFixer()
    success = fixer.fix_all_french_files_final()