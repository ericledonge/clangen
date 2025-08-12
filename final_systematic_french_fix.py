#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Correction systématique et validation finale de TOUS les textes français
"""

import json
import os
import re
from pathlib import Path

class SystematicFrenchValidator:
    def __init__(self):
        # Patterns systématiques pour détecter et corriger TOUT texte mélangé
        self.systematic_patterns = {
            # Événements de cérémonie
            r'\bIl is maintenant appelé (.+) et is celebrated pour son (.+)\b': 
                r'Il s\'appelle maintenant \1 et est célébré pour son \2',
            r'\bis celebrated pour son commitment\b': 'est célébré pour son engagement',
            r'\bis celebrated pour son (.+)\b': r'est célébré pour sa/son \1',
            
            # Interactions mentor-apprenti
            r'\bAs (.+) touche le museau avec (.+), il espère ce elle\'ll be a frais mentor\b':
                r'Alors que \1 touche le museau avec \2, il espère qu\'elle sera un bon mentor',
            r'\bqui ne veut pas assigner tâches ennuyeuses\b': 'qui ne voudra pas lui assigner des tâches ennuyeuses',
            r'\bN\'importe quoi mais ramasser de la mousse ou enlever les tiques\b':
                'N\'importe quoi sauf ramasser de la mousse ou enlever les tiques',
            r'\bfrais mentor\b': 'bon mentor',
            r'\bassigner tâches ennuyeuses\b': 'assigner des tâches ennuyeuses',
            
            # Événements de reconnaissance
            r'\bis reconnaissant ce (.+) has gardé a secret de la sienne\b':
                r'est reconnaissant que \1 ait gardé son secret',
            r'\bhas gardé a secret de la sienne\b': 'ait gardé son secret',
            
            # Patrouilles d'entraînement
            r'\bestime a petit overwhelmed trying entraîner par lui-même\b':
                'se sent un peu dépassé en essayant de s\'entraîner tout seul',
            r'\ba petit overwhelmed\b': 'un peu dépassé',
            r'\btrying entraîner par lui-même\b': 'en essayant de s\'entraîner tout seul',
            
            # Patterns généraux de détection anglais-français
            r'\bis (.+) et is (.+)\b': r'est \1 et est \2',
            r'\bhas (.+) a (.+)\b': r'a \1 un(e) \2',
            r'\bce (.+)\'ll be\b': r'qu\'\1 sera',
            r'\bne veut pas (.+)\b': r'ne voudra pas \1',
            r'\btrying (.+)\b': r'en essayant de \1',
            r'\bpar lui-même\b': 'tout seul',
            r'\bestime a (.+)\b': r'se sent \1',
            r'\boverwhelmed\b': 'dépassé',
            
            # Corrections de structure grammaticale
            r'\bmaintenant appelé\b': 'maintenant appelé',
            r'\bpour son commitment\b': 'pour son engagement',
            r'\btouche le museau avec\b': 'touche le museau avec',
            r'\bespère ce\b': 'espère que',
            r'\bfrais\b': 'bon/bonne',
            r'\btâches ennuyeuses\b': 'tâches ennuyeuses',
            r'\bramasser de la mousse\b': 'ramasser de la mousse',
            r'\benlever les tiques\b': 'enlever les tiques',
            r'\breconnaissant ce\b': 'reconnaissant que',
            r'\bgardé a secret\b': 'gardé un secret',
            r'\bde la sienne\b': 'le sien/son secret',
            
            # Termes individuels problématiques
            r'\bcommitment\b': 'engagement',
            r'\bfrais\b': 'bon',
            r'\bsecret de la sienne\b': 'son secret',
            r'\boverwhelmed\b': 'dépassé',
            r'\bentraîner\b': 's\'entraîner',
        }
        
        # Patterns pour détecter du texte encore mélangé (anglais dans français)
        self.detection_patterns = [
            r'\b(is|are|was|were|have|has|will|would|could|should)\b',
            r'\b(the|and|but|with|from|they|them|their|this|that)\b',
            r'\b(trying|feeling|looking|thinking|going|coming)\b',
            r'\b(commitment|overwhelmed|secret|fresh|mentor)\b',
            r'\b(celebrated|recognized|grateful|assign|tasks)\b',
            r'\bce\s+\w+\'ll\b',  # "ce il'll" patterns
            r'\b\w+\'ll\s+be\b',  # "will be" patterns
            r'\btrying\s+\w+\b',  # "trying to" patterns
        ]

    def detect_mixed_text(self, text):
        """Détecte si le texte contient encore de l'anglais mélangé"""
        if not isinstance(text, str):
            return False
            
        for pattern in self.detection_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True
        return False

    def fix_text_systematic(self, text):
        """Applique les corrections systématiques"""
        if not text or not isinstance(text, str):
            return text
            
        fixed_text = text
        
        # Appliquer toutes les corrections systématiques
        for pattern, replacement in self.systematic_patterns.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        return fixed_text

    def validate_and_fix_all_files(self):
        """Valide et corrige systématiquement TOUS les fichiers français"""
        french_path = Path("resources/lang/fr")
        if not french_path.exists():
            print("❌ Répertoire français non trouvé!")
            return
            
        mixed_files = []
        fixed_count = 0
        total_count = 0
        
        print("🔍 Validation systématique de TOUS les fichiers français...")
        print("=" * 60)
        
        # Phase 1: Détection de tous les textes mélangés
        for json_file in french_path.rglob("*.json"):
            total_count += 1
            
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Fonction récursive pour détecter le texte mélangé
                def detect_mixed_recursive(obj, path=""):
                    mixed_found = []
                    if isinstance(obj, dict):
                        for key, value in obj.items():
                            mixed_found.extend(detect_mixed_recursive(value, f"{path}.{key}"))
                    elif isinstance(obj, list):
                        for i, item in enumerate(obj):
                            mixed_found.extend(detect_mixed_recursive(item, f"{path}[{i}]"))
                    elif isinstance(obj, str):
                        if self.detect_mixed_text(obj):
                            mixed_found.append((path, obj))
                    return mixed_found
                
                mixed_texts = detect_mixed_recursive(data)
                if mixed_texts:
                    mixed_files.append((json_file, mixed_texts))
                    
            except Exception as e:
                print(f"❌ Erreur lors de la lecture de {json_file}: {e}")
        
        # Phase 2: Affichage des problèmes détectés
        if mixed_files:
            print(f"\n📋 PROBLÈMES DÉTECTÉS dans {len(mixed_files)} fichiers:")
            print("=" * 60)
            for file_path, mixed_texts in mixed_files[:5]:  # Afficher les 5 premiers
                print(f"\n📁 {file_path.relative_to(french_path)}")
                for path, text in mixed_texts[:3]:  # Afficher les 3 premiers problèmes
                    print(f"   🔍 {path}: '{text[:100]}...'")
                if len(mixed_texts) > 3:
                    print(f"   ... et {len(mixed_texts) - 3} autres")
            
            if len(mixed_files) > 5:
                print(f"\n... et {len(mixed_files) - 5} autres fichiers avec des problèmes")
        
        # Phase 3: Correction systématique
        print(f"\n🔧 CORRECTION de tous les fichiers...")
        print("=" * 60)
        
        for json_file in french_path.rglob("*.json"):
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
                        return self.fix_text_systematic(obj)
                    else:
                        return obj
                
                fixed_data = fix_all_recursive(data)
                
                # Sauvegarder
                with open(json_file, 'w', encoding='utf-8') as f:
                    json.dump(fixed_data, f, ensure_ascii=False, indent=2)
                
                fixed_count += 1
                
            except Exception as e:
                print(f"❌ Erreur avec {json_file}: {e}")
        
        # Phase 4: Validation finale
        print(f"\n✅ VALIDATION FINALE...")
        print("=" * 60)
        
        remaining_issues = 0
        for json_file in french_path.rglob("*.json"):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                def count_mixed_recursive(obj):
                    count = 0
                    if isinstance(obj, dict):
                        for value in obj.values():
                            count += count_mixed_recursive(value)
                    elif isinstance(obj, list):
                        for item in obj:
                            count += count_mixed_recursive(item)
                    elif isinstance(obj, str):
                        if self.detect_mixed_text(obj):
                            count += 1
                    return count
                
                remaining_issues += count_mixed_recursive(data)
                
            except:
                pass
        
        print(f"\n🎉 RÉSULTATS FINAUX:")
        print("=" * 60)
        print(f"📁 Fichiers traités: {fixed_count}/{total_count}")
        print(f"🔍 Problèmes initiaux détectés: {len(mixed_files)} fichiers")
        print(f"⚠️  Problèmes restants: {remaining_issues} textes")
        
        if remaining_issues == 0:
            print("✅ SUCCÈS TOTAL: Aucun texte mélangé français-anglais restant!")
        else:
            print(f"⚠️  Il reste {remaining_issues} textes à corriger manuellement")
        
        return remaining_issues == 0

if __name__ == "__main__":
    validator = SystematicFrenchValidator()
    success = validator.validate_and_fix_all_files()