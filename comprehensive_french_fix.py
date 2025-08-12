#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Correction complète et systématique de tous les textes français restants
"""

import json
import os
import re
from pathlib import Path

class ComprehensiveFrenchFixer:
    def __init__(self):
        # Patterns plus avancés pour les corrections
        self.comprehensive_patterns = {
            # Patrouilles - corrections spécifiques
            r'\bheads dehors patrouille\b': 'part en patrouille pour',
            r'\bpatrouille (.+)\'s frontières\b': r'patrouiller les frontières de \1',
            r'\bmais scents quelque chose along le frontières\b': 'mais sent quelque chose le long des frontières',
            r'\bchef patrouille : %\{chef\}\b': 'chef de patrouille : %{chef}',
            r'\bmembres patrouille :\b': 'membres de patrouille :',
            r'\bcompétences patrouille :\b': 'compétences de patrouille :',
            r'\btraits patrouille :\b': 'traits de patrouille :',
            r'\bAdvising, campkeeping\b': 'Conseil, entretien du camp',
            r'\badvising\b': 'conseil',
            r'\bcampkeeping\b': 'entretien du camp',
            r'\bcompassionate\b': 'compatissant',
            
            # Événements de patrouille
            r'\bAs (.+) is checking le frontière lines\b': r'Alors que \1 vérifie les lignes de frontière',
            r'\bils notice ce a (.+) scent has strayed dans leur territoire\b': r'il/elle remarque qu\'une odeur de \1 s\'est égarée sur leur territoire',
            r'\bMulberryClan scent\b': 'odeur du Clan des Mûres',
            r'\bhas strayed dans leur territoire\b': 's\'est égarée sur leur territoire',
            
            # Cérémonies - corrections avancées
            r'\bstands above le clan et proclaims ce (.+) shall maintenant be known as (.+), honorer (.+)\b': 
                r'se dresse au-dessus du clan et proclame que \1 sera désormais connu sous le nom de \2, honorant \3',
            r'\bhonorer son spirit\b': 'honorant son esprit',
            r'\bhonorer son logic\b': 'honorant sa logique',
            r'\ba été following le progress de (.+) pour lunes\b': r'a suivi les progrès de \1 pendant des lunes',
            r'\bet feels ce il is finally temps pour lui obtenir son guerrier nom\b': 'et estime qu\'il est enfin temps pour lui d\'obtenir son nom de guerrier',
            r'\bIl is granted le nom (.+) dans honneur de (.+)\b': r'Il reçoit le nom de \1 en l\'honneur de \2',
            
            # Descriptions de rôles - corrections complètes
            r'\bis (.+)\'s lieutenant\b': r'est le lieutenant de \1',
            r'\bLe lieutenant is le deuxième dans command, juste below le chef\b': 
                'Le lieutenant est le second dans la hiérarchie, juste en dessous du chef',
            r'\bIls advise le chef et organize daily patrouilles alongside normal guerrier duties\b':
                'Il conseille le chef et organise les patrouilles quotidiennes en plus de ses devoirs normaux de guerrier',
            r'\bTypically, a lieutenant is personally appointed par le current chef\b':
                'Typiquement, un lieutenant est personnellement nommé par le chef actuel',
            r'\bAs dictated par le Guerrier Code\b': 'Comme dicté par le Code du Guerrier',
            r'\btout deputies doit entraîner least one apprenti avant appointment\b':
                'tous les lieutenants doivent entraîner au moins un apprenti avant leur nomination',
            r'\bLe lieutenant succeeds le chef si ils die ou retire\b':
                'Le lieutenant succède au chef s\'il meurt ou prend sa retraite',
                
            # Corrections générales avancées
            r'\bscaleclan\b': 'Clan des Écailles',
            r'\bScaleClan\b': 'Clan des Écailles',
            r'\bMulberryClan\b': 'Clan des Mûres',
            r'\bpromote, switch\b': 'promouvoir, changer',
            r'\bBeaucoup d\'enjeux encore dans\b': 'Il y a encore beaucoup de problèmes dans',
            r'\bPatrouilles, Evenements et roles\b': 'les Patrouilles, les Événements et les rôles',
            
            # Corrections pour les termes techniques communs
            r'\bfrontière lines\b': 'lignes de frontière',
            r'\bfrontières\b': 'frontières',
            r'\bterritoire\b': 'territoire',
            r'\bscent\b': 'odeur',
            r'\bstrayed\b': 'égaré',
            r'\bprogress\b': 'progrès',
            r'\bspirit\b': 'esprit',
            r'\blogic\b': 'logique',
            r'\bcommand\b': 'commandement',
            r'\bappointed\b': 'nommé',
            r'\bsucceeds\b': 'succède',
            r'\bretire\b': 'retraite',
            
            # Structures grammaticales communes
            r'\bce (.+) shall\b': r'que \1 sera',
            r'\bmaintenant be known as\b': 'désormais connu sous le nom de',
            r'\bdans honneur de\b': 'en l\'honneur de',
            r'\bpour lunes\b': 'pendant des lunes',
            r'\bfinally temps pour\b': 'enfin temps pour',
            r'\bobtenir son\b': 'obtenir son',
            r'\bil is granted\b': 'il reçoit',
            r'\bjuste below\b': 'juste en dessous de',
            r'\balongside normal\b': 'en plus de ses devoirs normaux de',
            r'\bavant appointment\b': 'avant leur nomination',
            r'\bsi ils die ou\b': 's\'il meurt ou',
            
            # Corrections pour les noms propres et titres
            r'\bguerrier nom\b': 'nom de guerrier',
            r'\bguerrier duties\b': 'devoirs de guerrier',
            r'\bGuerrier Code\b': 'Code du Guerrier',
            r'\bcurrent chef\b': 'chef actuel',
            r'\ble chef\b': 'le chef',
            r'\ble lieutenant\b': 'le lieutenant',
        }
        
        # Corrections de mots isolés spécifiques au contexte
        self.context_word_fixes = {
            'dehors': 'en dehors',
            'scents': 'sent',
            'quelque': 'quelque',
            'along': 'le long de',
            'notice': 'remarque',
            'strayed': 'égarée',
            'dans': 'dans',
            'leur': 'leur',
            'stands': 'se dresse',
            'above': 'au-dessus de',
            'proclaims': 'proclame',
            'shall': 'sera',
            'known': 'connu',
            'following': 'suivi',
            'feels': 'estime',
            'finally': 'enfin',
            'temps': 'temps',
            'granted': 'reçoit',
            'command': 'commandement',
            'organize': 'organise',
            'daily': 'quotidiennes',
            'appointed': 'nommé',
            'dictated': 'dicté',
            'least': 'au moins',
            'appointment': 'nomination',
            'succeeds': 'succède',
            'retire': 'retraite',
        }

    def fix_text_comprehensive(self, text):
        """Applique toutes les corrections de façon complète"""
        if not text or not isinstance(text, str):
            return text
            
        fixed_text = text
        
        # Appliquer d'abord les corrections de patterns complexes
        for pattern, replacement in self.comprehensive_patterns.items():
            fixed_text = re.sub(pattern, replacement, fixed_text, flags=re.IGNORECASE)
        
        # Puis les corrections de mots en contexte
        for en_word, fr_word in self.context_word_fixes.items():
            pattern = r'\b' + re.escape(en_word) + r'\b'
            fixed_text = re.sub(pattern, fr_word, fixed_text, flags=re.IGNORECASE)
        
        return fixed_text

    def fix_all_french_files(self):
        """Corrige tous les fichiers français de façon systématique"""
        french_path = Path("resources/lang/fr")
        if not french_path.exists():
            print("Répertoire français non trouvé!")
            return
            
        fixed_count = 0
        total_count = 0
        
        print("🔄 Correction complète de tous les fichiers français...")
        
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
                        return self.fix_text_comprehensive(obj)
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
        
        print(f"\n🎉 Correction terminée: {fixed_count}/{total_count} fichiers traités")

if __name__ == "__main__":
    fixer = ComprehensiveFrenchFixer()
    fixer.fix_all_french_files()