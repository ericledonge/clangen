#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script pour corriger le mélange français-anglais dans les fichiers de patrouilles
Détecte et retraduit complètement les textes problématiques en français pur
"""

import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple, Any

class PatrolTranslationFixer:
    def __init__(self, patrols_dir: str):
        self.patrols_dir = Path(patrols_dir)
        self.stats = {
            'files_processed': 0,
            'files_modified': 0,
            'mixed_texts_found': 0,
            'mixed_texts_fixed': 0,
            'examples_before_after': []
        }
        
        # Patterns pour détecter le mélange français-anglais
        self.mixed_patterns = [
            r'La patrouille.*\b(the|and|of|with|in|on|at|to|for|from|by|is|are|was|were|have|has|had|will|would|could|should|can|may|might|must)\b',
            r'\b(avec|et|de|du|des|le|la|les|un|une|des|dans|sur|pour|par|à|au|aux)\b.*\b(the|and|of|with|in|on|at|to|for|from|by|is|are|was|were|have|has|had|will|would|could|should|can|may|might|must)\b',
            r'\b(p_l|r_c|s_c|n_c:\d+)\b.*\b(decides|finds|sees|hears|catches|misses|approaches|leaves|brings|joins|thanks|promises)\b.*\b(de|du|des|le|la|les|avec|et|pour|par|à|au|aux|dans|sur)\b',
            r'\bscents?\s+(a|an)\b.*\b(sur|dans|près)\b',
            r'\b(comes|brings|approaches|catches|finds|decides)\s+(across|to|at|for|from|with)\b.*\b(de|du|des|avec|et|pour|par)\b'
        ]
        
        # Dictionnaire de traductions pour corriger automatiquement
        self.translations = {
            # Expressions courantes
            "La patrouille": "La patrouille",
            "comes across": "rencontre",
            "decides to": "décide de",
            "looks for": "cherche",
            "other prey": "d'autres proies",
            "catches the": "attrape le/la",
            "misses the": "rate le/la",
            "approaches the": "s'approche du/de la",
            "finds a": "trouve un/une",
            "sees some": "voit quelques",
            "brings back": "ramène",
            "joins the Clan": "rejoint le Clan",
            "thanks them": "les remercie",
            "promises to": "promet de",
            "repay them": "les rembourser",
            "being the best": "être le/la meilleur(e)",
            "warrior they can": "guerrier(ère) possible",
            "leaves alone": "laisse tranquille",
            "scents a": "sent un/une",
            "on the territory": "sur le territoire",
            "confront the": "confronte le/la",
            "quickly surrenders": "se rend rapidement",
            "begs for": "supplie pour",
            "shelter": "un abri",
            "isn't worth": "ne vaut pas",
            "their time": "leur temps",
            "is allowed to": "est autorisé(e) à",
            "bringing along": "amenant avec",
            "litter of": "portée de",
            "hungry kits": "chatons affamés",
            "wounded cat": "chat blessé",
            "near the": "près du/de la",
            "Thunderpath": "Chemin du Tonnerre",
            "signs of life": "signes de vie",
            "some hesitation": "quelques hésitations",
            "so that they": "pour qu'ils/elles",
            "can be treated": "puissent être soigné(e)s",
            "by the": "par le/la",
            "medicine cat": "guérisseur/guérisseuse",
            "profusely": "profusément",
            "already hunting": "chasse déjà",
            "with their": "avec leurs",
            "ancestors": "ancêtres",
            "makes a note": "prend note",
            "but it'll": "mais il faudra",
            "have to wait": "attendre",
            "till they're": "jusqu'à ce qu'ils/elles soient",
            "done with": "terminé(e)s avec",
            "this and": "ceci et",
            "back to camp": "de retour au camp",
            "falls over": "tombe sur",
            "hissing queen": "reine qui crache",
            "with surprise": "de surprise",
            "never letting": "ne jamais laisser",
            "herself be": "elle-même être",
            "taken": "prise",
            "grabs something": "attrape quelque chose",
            "and flees": "et s'enfuit",
            "regroups": "se regroupe",
            "distressed calls": "appels détressés",
            "other kittens": "autres chatons",
            "no guarantee": "aucune garantie",
            "still in": "toujours dans",
            "the area": "la zone",
            "ears perk up": "oreilles se dressent",
            "pick up": "capter",
            "their scent": "leur odeur",
            "basking on": "se prélassant sur",
            "Twoleg rubbish": "détritus de Bipède",
            "when they": "quand ils/elles",
            "spot": "aperçoivent",
            "jumps down": "saute",
            "trotting over": "trottant vers",
            "tail up": "queue en l'air",
            "happily touching": "touchant joyeusement",
            "noses": "museau à museau",
            "every heartbeat": "chaque battement de cœur",
            "spent with": "passé avec",
            "has been": "a été",
            "uncertain": "incertain",
            "new": "nouveau/nouvelle",
            "exciting": "excitant(e)",
            "as temporary": "aussi temporaire",
            "flower's bloom": "floraison d'une fleur",
            "isn't coming": "ne vient pas",
            "home with": "à la maison avec",
            "accepted that": "accepté cela",
            "can still": "peuvent encore",
            "see each other": "se voir",
            "as long as": "tant que",
            "lingers near": "traîne près",
            "borders": "frontières",
            "heart leaps": "cœur bondit",
            "drops with": "tombe à",
            "every single": "chaque",
            "visit": "visite",
            "each time": "à chaque fois",
            "gamble on": "pari sur",
            "hidden love": "amour caché",
            "still be there": "sera encore là",
            "stolen moment": "moment volé",
            "will fight for": "se battra pour",
            "please": "s'il vous plaît",
            "come back": "reviens",
            "stay": "reste",
            "sweetest times": "moments les plus doux",
            "last the": "durent le",
            "least long": "moins longtemps",
            "the thing is": "le fait est que",
            "can go with": "peut aller avec",
            "new medicine cat": "nouveau/nouvelle guérisseur/guérisseuse",
            "welcomed in": "accueilli(e) dans",
            "along with": "avec"
        }
        
        # Patterns pour préserver les codes du jeu
        self.game_code_pattern = r'\{[^}]+\}'
        self.variable_pattern = r'\b(p_l|r_c|s_c|n_c:\d+|c_n)\b'

    def detect_mixed_language(self, text: str) -> bool:
        """Détecte si un texte contient un mélange français-anglais"""
        if not isinstance(text, str):
            return False
            
        # Vérifie chaque pattern de mélange
        for pattern in self.mixed_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True
        return False

    def preserve_game_codes(self, text: str) -> Tuple[str, Dict[str, str]]:
        """Préserve les codes du jeu en les remplaçant par des placeholders"""
        placeholders = {}
        counter = 0
        
        # Préserver les codes entre accolades
        def replace_code(match):
            nonlocal counter
            placeholder = f"__GAME_CODE_{counter}__"
            placeholders[placeholder] = match.group(0)
            counter += 1
            return placeholder
        
        # Préserver les variables
        def replace_var(match):
            nonlocal counter  
            placeholder = f"__GAME_VAR_{counter}__"
            placeholders[placeholder] = match.group(0)
            counter += 1
            return placeholder
            
        preserved_text = re.sub(self.game_code_pattern, replace_code, text)
        preserved_text = re.sub(self.variable_pattern, replace_var, preserved_text)
        
        return preserved_text, placeholders

    def restore_game_codes(self, text: str, placeholders: Dict[str, str]) -> str:
        """Restaure les codes du jeu à partir des placeholders"""
        for placeholder, original in placeholders.items():
            text = text.replace(placeholder, original)
        return text

    def translate_to_pure_french(self, text: str) -> str:
        """Traduit un texte en français pur en corrigeant le mélange"""
        if not isinstance(text, str) or not text.strip():
            return text
            
        # Préserver les codes du jeu
        preserved_text, placeholders = self.preserve_game_codes(text)
        
        # Appliquer les traductions automatiques
        translated = preserved_text
        for english, french in self.translations.items():
            # Utiliser des remplacements sensibles à la casse
            translated = re.sub(r'\b' + re.escape(english) + r'\b', french, translated, flags=re.IGNORECASE)
        
        # Corrections spécifiques pour les patterns courants
        corrections = [
            (r'\bLa patrouille\s+comes across\b', 'La patrouille rencontre'),
            (r'\bLa patrouille\s+decides?\s+to\b', 'La patrouille décide de'),
            (r'\bLa patrouille\s+catches?\b', 'La patrouille attrape'),
            (r'\bLa patrouille\s+misses?\b', 'La patrouille rate'),
            (r'\bLa patrouille\s+approaches?\b', 'La patrouille s\'approche de'),
            (r'\bLa patrouille\s+finds?\b', 'La patrouille trouve'),
            (r'\bLa patrouille\s+sees?\b', 'La patrouille voit'),
            (r'\bscents?\s+a\s+(\w+)\s+sur\b', r'sent un(e) \1 sur'),
            (r'\bscents?\s+an?\s+(\w+)\s+près\s+de\b', r'sent un(e) \1 près du/de la'),
            (r'\bisn\'t worth their time\b', 'ne vaut pas leur temps'),
            (r'\bis allowed à join\b', 'est autorisé(e) à rejoindre'),
            (r'\bbringing along\b', 'amenant avec'),
            (r'\bhungry kits\b', 'chatons affamés'),
            (r'\bwounded cat\b', 'chat blessé'),
            (r'\bprès de the\b', 'près du/de la'),
            (r'\bmedicine cat\b', 'guérisseur/guérisseuse'),
            (r'\bthanks them profusely\b', 'les remercie profusément'),
            (r'\bpromises à repay them\b', 'promet de les rembourser'),
            (r'\bpar joining the Clan\b', 'en rejoignant le Clan'),
            (r'\bet being the best warrior\b', 'et en étant le/la meilleur(e) guerrier(ère)'),
            (r'\bcan be treated par the\b', 'puissent être soigné(e)s par le/la'),
            (r'\balready hunting avec\b', 'chasse déjà avec'),
            (r'\bmakes a note de it\b', 'en prend note'),
            (r'\bmais it\'ll have à wait\b', 'mais il faudra attendre'),
            (r'\bdone avec this et back à camp\b', 'terminé(e)s avec ceci et de retour au camp'),
            (r'\bfalls over a hissing queen\b', 'tombe sur une reine qui crache'),
            (r'\bReeling avec surprise\b', 'Chancelant de surprise'),
            (r'\bgrabs something et flees\b', 'attrape quelque chose et s\'enfuit'),
            (r'\bdistressed calls de her other kittens\b', 'appels détressés de ses autres chatons'),
            (r'\bstill dans the area\b', 'toujours dans la zone'),
            (r'\bears perk up à pick up\b', 'oreilles se dressent pour capter'),
            (r'\bbasking sur some Twoleg rubbish\b', 'se prélassant sur des détritus de Bipède'),
            (r'\btrotting over avec tail up\b', 'trottant avec la queue en l\'air'),
            (r'\bhappily touching noses avec\b', 'touchant joyeusement museau contre museau avec'),
            (r'\bspent avec .+ has been\b', lambda m: m.group(0).replace('spent avec', 'passé avec').replace('has been', 'a été')),
            (r'\bcoming home avec\b', 'rentrant à la maison avec'),
            (r'\blingers près de .+\'s borders\b', lambda m: m.group(0).replace('lingers près de', 'traîne près des').replace('borders', 'frontières')),
            (r'\bheart leaps et drops avec\b', 'cœur bondit et tombe à'),
            (r'\bgamble sur if\b', 'pari sur si'),
            (r'\bstolen moment\b', 'moment volé'),
            (r'\bwill fight pour them\b', 'se battra pour eux/elles'),
            (r'\bcome back à\b', 'reviens à'),
            (r'\bcan go avec\b', 'peut aller avec'),
            (r'\bwelcomed dans the Clan along avec\b', 'accueilli(e) dans le Clan avec')
        ]
        
        for pattern, replacement in corrections:
            if callable(replacement):
                translated = re.sub(pattern, replacement, translated, flags=re.IGNORECASE)
            else:
                translated = re.sub(pattern, replacement, translated, flags=re.IGNORECASE)
        
        # Corrections finales pour nettoyer
        final_corrections = [
            (r'\bthe\s+(cat|queen|loner|kittypet|warrior|medicine\s+cat|Clan|territory|camp|borders|area|Thunderpath)\b', 
             lambda m: f"le/la {m.group(1)}" if m.group(1) in ['cat', 'queen', 'loner', 'kittypet', 'warrior'] 
             else f"le {m.group(1)}" if m.group(1) in ['Clan', 'camp', 'Thunderpath']
             else f"le {m.group(1).replace('medicine cat', 'guérisseur/guérisseuse')}"
             if 'medicine cat' in m.group(1)
             else f"les {m.group(1)}" if m.group(1) == 'borders'
             else f"la {m.group(1)}" if m.group(1) in ['territory', 'area']
             else m.group(0)),
            (r'\band\b', 'et'),
            (r'\bwith\b', 'avec'),
            (r'\bof\b', 'de'),
            (r'\bin\b(?!\s+the)', 'dans'),
            (r'\bon\b(?!\s+the)', 'sur'),
            (r'\bto\b(?!\s+the)', 'à'),
            (r'\bfor\b(?!\s+the)', 'pour'),
            (r'\bfrom\b', 'de'),
            (r'\bby\b(?!\s+the)', 'par'),
            (r'\bbut\b', 'mais'),
            (r'\bor\b', 'ou'),
            (r'\bif\b', 'si'),
            (r'\bthat\b(?!\s+they)', 'que'),
            (r'\bthey\b(?!\s+can)', 'ils/elles'),
            (r'\btheir\b', 'leur'),
            (r'\bthem\b', 'eux/elles'),
            (r'\bthis\b', 'ceci/cela'),
            (r'\bsome\b', 'quelques'),
            (r'\bmany\b', 'beaucoup de'),
            (r'\bmuch\b', 'beaucoup'),
            (r'\bvery\b', 'très'),
            (r'\bso\b(?!\s+that)', 'si/tellement'),
            (r'\btoo\b', 'aussi/trop'),
            (r'\balso\b', 'aussi'),
            (r'\beven\b', 'même'),
            (r'\bstill\b(?!\s+in)', 'encore'),
            (r'\bjust\b', 'juste'),
            (r'\bonly\b', 'seulement'),
            (r'\balways\b', 'toujours'),
            (r'\bnever\b', 'jamais'),
            (r'\bsometimes\b', 'parfois'),
            (r'\boften\b', 'souvent')
        ]
        
        for pattern, replacement in final_corrections:
            if callable(replacement):
                translated = re.sub(pattern, replacement, translated, flags=re.IGNORECASE)
            else:
                translated = re.sub(pattern, replacement, translated, flags=re.IGNORECASE)
        
        # Restaurer les codes du jeu
        final_text = self.restore_game_codes(translated, placeholders)
        
        return final_text

    def process_json_content(self, data: Any) -> Tuple[Any, bool]:
        """Traite récursivement le contenu JSON pour corriger les textes"""
        modified = False
        
        if isinstance(data, dict):
            for key, value in data.items():
                if key in ['text', 'intro_text', 'decline_text'] and isinstance(value, str):
                    if self.detect_mixed_language(value):
                        original = value
                        corrected = self.translate_to_pure_french(value)
                        if original != corrected:
                            data[key] = corrected
                            modified = True
                            self.stats['mixed_texts_found'] += 1
                            self.stats['mixed_texts_fixed'] += 1
                            
                            # Garder quelques exemples pour les statistiques
                            if len(self.stats['examples_before_after']) < 10:
                                self.stats['examples_before_after'].append({
                                    'before': original,
                                    'after': corrected
                                })
                else:
                    processed_value, value_modified = self.process_json_content(value)
                    if value_modified:
                        data[key] = processed_value
                        modified = True
                        
        elif isinstance(data, list):
            for i, item in enumerate(data):
                processed_item, item_modified = self.process_json_content(item)
                if item_modified:
                    data[i] = processed_item
                    modified = True
        
        return data, modified

    def process_file(self, file_path: Path) -> bool:
        """Traite un fichier JSON individual"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            processed_data, modified = self.process_json_content(data)
            
            if modified:
                # Sauvegarder avec une indentation propre
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(processed_data, f, ensure_ascii=False, indent=4)
                print(f"✅ Modifié: {file_path}")
                return True
            else:
                print(f"⚪ Aucun changement: {file_path}")
                return False
                
        except json.JSONDecodeError as e:
            print(f"❌ Erreur JSON dans {file_path}: {e}")
            return False
        except Exception as e:
            print(f"❌ Erreur dans {file_path}: {e}")
            return False

    def process_all_files(self):
        """Traite tous les fichiers dans le dossier patrols/"""
        print(f"🔍 Analyse du dossier: {self.patrols_dir}")
        
        json_files = list(self.patrols_dir.rglob("*.json"))
        print(f"📁 {len(json_files)} fichiers JSON trouvés")
        
        for file_path in json_files:
            self.stats['files_processed'] += 1
            if self.process_file(file_path):
                self.stats['files_modified'] += 1

    def print_statistics(self):
        """Affiche les statistiques finales"""
        print("\n" + "="*60)
        print("📊 STATISTIQUES FINALES")
        print("="*60)
        print(f"📁 Fichiers traités: {self.stats['files_processed']}")
        print(f"✏️  Fichiers modifiés: {self.stats['files_modified']}")
        print(f"🔍 Textes mélangés détectés: {self.stats['mixed_texts_found']}")
        print(f"✅ Textes mélangés corrigés: {self.stats['mixed_texts_fixed']}")
        print(f"📈 Taux de réussite: {(self.stats['mixed_texts_fixed']/max(1, self.stats['mixed_texts_found']))*100:.1f}%")
        
        if self.stats['examples_before_after']:
            print("\n🔥 EXEMPLES AVANT/APRÈS:")
            print("-"*60)
            for i, example in enumerate(self.stats['examples_before_after'][:5], 1):
                print(f"\n{i}. AVANT:")
                print(f"   {example['before']}")
                print(f"   APRÈS:")
                print(f"   {example['after']}")

def main():
    patrols_dir = "/Users/eri1led/Perso/clangen/resources/lang/fr/patrols"
    
    if not os.path.exists(patrols_dir):
        print(f"❌ Erreur: Le dossier {patrols_dir} n'existe pas!")
        sys.exit(1)
    
    print("🚀 Démarrage de la correction des traductions de patrouilles...")
    print("🎯 Objectif: Éliminer le mélange français-anglais")
    
    fixer = PatrolTranslationFixer(patrols_dir)
    fixer.process_all_files()
    fixer.print_statistics()
    
    print("\n✨ Correction terminée!")

if __name__ == "__main__":
    main()