#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Correction spécifique des exemples mentionnés par l'utilisateur
"""

import json
import os
import re
from pathlib import Path

class SpecificExamplesFixer:
    def __init__(self):
        # Corrections spécifiques pour les exemples exacts de l'utilisateur
        self.specific_fixes = {
            # Événements spécifiques mentionnés
            r'\bIl is maintenant appelé Mousepeak et is celebrated pour son commitment\b':
                'Il s\'appelle maintenant Mousepeak et est célébré pour son engagement',
            
            r'\bAs Mossypaw touche le museau avec Thriftfeather, il espère ce elle\'ll be a frais mentor qui ne veut pas assigner tâches ennuyeuses\b':
                'Alors que Mossypaw touche le museau avec Thriftfeather, il espère qu\'elle sera un bon mentor qui ne voudra pas lui assigner des tâches ennuyeuses',
            
            r'\bN\'importe quoi mais ramasser de la mousse ou enlever les tiques\b':
                'N\'importe quoi sauf ramasser de la mousse ou enlever les tiques',
            
            r'\bFireshade is reconnaissant ce Ruecloud has gardé a secret de la sienne\b':
                'Fireshade est reconnaissant que Ruecloud ait gardé son secret',
            
            # Patrouilles spécifiques mentionnées
            r'\bSpecklestar estime a petit overwhelmed trying entraîner par lui-même\b':
                'Specklestar se sent un peu dépassé en essayant de s\'entraîner tout seul',
            
            # Corrections de termes individuels problématiques
            r'\bis celebrated pour\b': 'est célébré pour',
            r'\bcommitment\b': 'engagement',
            r'\btouche le museau avec\b': 'touche le museau avec',
            r'\bespère ce elle\'ll be\b': 'espère qu\'elle sera',
            r'\bfrais mentor\b': 'bon mentor',
            r'\bne veut pas assigner\b': 'ne voudra pas assigner',
            r'\btâches ennuyeuses\b': 'tâches ennuyeuses',
            r'\bmais ramasser\b': 'sauf ramasser',
            r'\bis reconnaissant ce\b': 'est reconnaissant que',
            r'\bhas gardé a secret de la sienne\b': 'ait gardé son secret',
            r'\bestime a petit overwhelmed\b': 'se sent un peu dépassé',
            r'\btrying entraîner par lui-même\b': 'en essayant de s\'entraîner tout seul',
            
            # Autres patterns communs problématiques
            r'\bis (.+) et is (.+)\b': r'est \1 et est \2',
            r'\bhas (.+) a (.+)\b': r'a \1 un(e) \2',
            r'\bce (.+)\'ll be\b': r'qu\'\1 sera',
            r'\btrying (.+)\b': r'en essayant de \1',
            r'\bestime a (.+)\b': r'se sent \1',
            r'\bpar lui-même\b': 'tout seul',
            r'\bpetit overwhelmed\b': 'un peu dépassé',
            r'\boverwhelmed\b': 'dépassé',
        }

    def fix_text_specific(self, text):
        """Applique les corrections spécifiques aux exemples de l'utilisateur"""
        if not text or not isinstance(text, str):
            return text
            
        fixed_text = text
        
        # Appliquer toutes les corrections spécifiques
        for pattern, replacement in self.specific_fixes.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        return fixed_text

    def fix_user_examples(self):
        """Corrige spécifiquement les fichiers susceptibles de contenir les exemples de l'utilisateur"""
        
        # Fichiers prioritaires qui contiennent probablement les problèmes mentionnés
        priority_files = [
            "resources/lang/fr/hardcoded.fr.json",
            "resources/lang/fr/events/ceremonies/ceremony-master.json",
            "resources/lang/fr/events/relationship_events/normal_interactions/romance/increase.json",
            "resources/lang/fr/events/relationship_events/normal_interactions/trust/increase.json",
            "resources/lang/fr/patrols/general/training.json",
            "resources/lang/fr/screens/events.fr.json",
        ]
        
        # Ajouter tous les fichiers d'événements et de patrouilles
        french_path = Path("resources/lang/fr")
        if french_path.exists():
            for event_file in (french_path / "events").rglob("*.json"):
                priority_files.append(str(event_file))
            for patrol_file in (french_path / "patrols").rglob("*.json"):
                priority_files.append(str(patrol_file))
        
        fixed_count = 0
        examples_found = []
        
        print("🎯 Correction spécifique des exemples de l'utilisateur...")
        print("=" * 50)
        
        for file_path in priority_files:
            if not os.path.exists(file_path):
                continue
                
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Vérifier si le fichier contient les problèmes spécifiques
                original_content = content
                
                # Charger et traiter le JSON
                data = json.loads(content)
                
                def fix_recursive(obj):
                    if isinstance(obj, dict):
                        return {key: fix_recursive(value) for key, value in obj.items()}
                    elif isinstance(obj, list):
                        return [fix_recursive(item) for item in obj]
                    elif isinstance(obj, str):
                        fixed = self.fix_text_specific(obj)
                        if fixed != obj:
                            examples_found.append((file_path, obj[:100], fixed[:100]))
                        return fixed
                    else:
                        return obj
                
                fixed_data = fix_recursive(data)
                
                # Sauvegarder si des changements ont été faits
                new_content = json.dumps(fixed_data, ensure_ascii=False, indent=2)
                if new_content != original_content:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    
                    print(f"✓ {file_path}")
                    fixed_count += 1
                    
            except Exception as e:
                print(f"✗ Erreur avec {file_path}: {e}")
        
        print(f"\n📋 EXEMPLES CORRIGÉS:")
        print("=" * 50)
        for file_path, before, after in examples_found[:10]:  # Afficher les 10 premiers
            print(f"📁 {Path(file_path).name}")
            print(f"   ❌ Avant: '{before}...'")
            print(f"   ✅ Après: '{after}...'\n")
        
        if len(examples_found) > 10:
            print(f"... et {len(examples_found) - 10} autres corrections")
        
        print(f"\n🎉 RÉSULTATS:")
        print("=" * 50)
        print(f"📁 Fichiers modifiés: {fixed_count}")
        print(f"🔧 Corrections appliquées: {len(examples_found)}")
        
        return len(examples_found) > 0

if __name__ == "__main__":
    fixer = SpecificExamplesFixer()
    success = fixer.fix_user_examples()