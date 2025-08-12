#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Nettoyage final des traductions françaises
"""

import json
import re
from pathlib import Path

def final_cleanup():
    """Corrections finales très spécifiques"""
    ceremony_file = Path("resources/lang/fr/events/ceremonies/ceremony-master.json")
    
    if not ceremony_file.exists():
        print(f"Fichier {ceremony_file} non trouvé")
        return
    
    print(f"Nettoyage final de {ceremony_file}")
    
    try:
        with open(ceremony_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Corrections très spécifiques pour les cérémonies
        corrections = [
            (r'm_c a atteint le age six lunes et a été a fait un apprenti\.', 
             'm_c a atteint l\'âge de six lunes et a été fait(e) apprenti(e).'),
            (r'm_c a atteint le age six lunes et a été a fait un apprenti, avec \(mentor\) comme', 
             'm_c a atteint l\'âge de six lunes et a été fait(e) apprenti(e), avec (mentor) comme'),
            (r'Newly-made apprenti m_c touches noses avec', 
             'Le nouvel apprenti m_c touche le museau avec'),
            (r'm_c carefully touches noses avec {PRONOUN/m_c/poss} nouveau mentor', 
             'm_c touche délicatement le museau avec {PRONOUN/m_c/poss} nouveau mentor'),
             
        ]
        
        # Appliquer toutes les corrections
        for pattern, replacement in corrections:
            content = re.sub(pattern, replacement, content, flags=re.IGNORECASE | re.MULTILINE)
        
        # Sauvegarder
        with open(ceremony_file, 'w', encoding='utf-8') as f:
            f.write(content)
            
        print("✓ Nettoyage final terminé")
        
    except Exception as e:
        print(f"✗ Erreur: {e}")

if __name__ == "__main__":
    final_cleanup()