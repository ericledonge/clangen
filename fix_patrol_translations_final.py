#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script FINAL pour corriger les derniers résidus de mélange français-anglais
Version 3.0 - Correction fine et traduction manuelle spécialisée
"""

import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple, Any

class PatrolTranslationFixerFinal:
    def __init__(self, patrols_dir: str):
        self.patrols_dir = Path(patrols_dir)
        self.stats = {
            'files_processed': 0,
            'files_modified': 0,
            'mixed_texts_found': 0,
            'mixed_texts_fixed': 0,
            'examples_before_after': []
        }
        
        # Patterns pour détecter les derniers résidus anglais
        self.remaining_english_patterns = [
            r'\b(look|looks|looking)\s+(for|at|to|from|into|after|around|over|under|through|across|about)\b',
            r'\b(interested|interesting)\b',
            r'\b(litter)\s+(de|of)\b',
            r'\bnarrchouettey\b',
            r'\bmisses\b',
            r'\bneeds\b',
            r'\bwants\b',
            r'\bgets\b',
            r'\bgoes\b',
            r'\bcomes\b',
            r'\btries\b',
            r'\bstops\b',
            r'\bstarts\b',
            r'\bmoves\b',
            r'\bwalks\b',
            r'\bruns\b',
            r'\bjumps\b',
            r'\bclimbs\b',
            r'\bswims\b',
            r'\bflies\b',
            r'\bhides\b',
            r'\bshows\b',
            r'\bgives\b',
            r'\btakes\b',
            r'\bmakes\b',
            r'\bbreaks\b',
            r'\bfixes\b',
            r'\bbuilds\b',
            r'\bfinds\b',
            r'\bloses\b',
            r'\bwins\b',
            r'\bfails\b',
            r'\bsucceeds\b',
            r'\bhelps\b',
            r'\bhurts\b',
            r'\bheals\b',
            r'\bsaves\b',
            r'\bkills\b',
            r'\bdies\b',
            r'\blives\b',
            r'\bborn\b',
            r'\bgrows\b',
            r'\bages\b',
            r'\bchanges\b',
            r'\bbecomes\b',
            r'\bremains\b',
            r'\bstays\b',
            r'\bleaves\b',
            r'\barrives\b',
            r'\breturns\b',
            r'\bvisits\b',
            r'\bmeets\b',
            r'\bgreets\b',
            r'\bwelcomes\b',
            r'\binvites\b',
            r'\baccepts\b',
            r'\brejects\b',
            r'\brefuses\b',
            r'\bdenies\b',
            r'\badmits\b',
            r'\bconfesses\b',
            r'\blies\b',
            r'\btells\b',
            r'\bsays\b',
            r'\bspeaks\b',
            r'\btalks\b',
            r'\bwhispers\b',
            r'\bshouts\b',
            r'\bscreams\b',
            r'\bcries\b',
            r'\blaughs\b',
            r'\bsmiles\b',
            r'\bfrowns\b',
            r'\bgrins\b',
            r'\bsighs\b',
            r'\byawns\b',
            r'\bbreathes\b',
            r'\bpants\b',
            r'\bgasps\b',
            r'\bchokes\b',
            r'\bcoughs\b',
            r'\bsneezes\b',
            r'\bhiccups\b',
            r'\beats\b',
            r'\bdrinks\b',
            r'\bswallows\b',
            r'\bchews\b',
            r'\bbites\b',
            r'\blicks\b',
            r'\btastes\b',
            r'\bsmells\b',
            r'\bsniffs\b',
            r'\bhears\b',
            r'\blistens\b',
            r'\bsees\b',
            r'\blooks\b',
            r'\bwatches\b',
            r'\bobserves\b',
            r'\bnotices\b',
            r'\bspots\b',
            r'\bfinds\b',
            r'\bsearches\b',
            r'\bseeks\b',
            r'\bhunts\b',
            r'\btracks\b',
            r'\bfollows\b',
            r'\bchases\b',
            r'\bruns\b',
            r'\bwalks\b',
            r'\btrots\b',
            r'\bgallops\b',
            r'\bcrawls\b',
            r'\bclimbs\b',
            r'\bjumps\b',
            r'\bleaps\b',
            r'\bflies\b',
            r'\bswims\b',
            r'\bdives\b',
            r'\bfloats\b',
            r'\bsinks\b',
            r'\bfalls\b',
            r'\brises\b',
            r'\blifts\b',
            r'\bcarries\b',
            r'\bdrags\b',
            r'\bpushes\b',
            r'\bpulls\b',
            r'\bholds\b',
            r'\bgrasps\b',
            r'\bgrabs\b',
            r'\bcatches\b',
            r'\bthrows\b',
            r'\bdrops\b',
            r'\bplaces\b',
            r'\bputs\b',
            r'\bsets\b',
            r'\blays\b',
            r'\brests\b',
            r'\bsleeps\b',
            r'\bdreams\b',
            r'\bwakes\b',
        ]
        
        # Dictionnaire spécialisé pour les dernières corrections
        self.final_corrections = {
            # Corrections spécifiques aux contextes détectés
            "à look pour": "de chercher",
            "à look for": "de chercher", 
            "look pour": "cherche",
            "look for": "cherche",
            "looks pour": "cherche",
            "looks for": "cherche",
            "looking pour": "cherchant",
            "looking for": "cherchant",
            "interested": "intéressé(e)",
            "interesting": "intéressant(e)",
            "litter de": "portée de",
            "litter of": "portée de",
            "narrchouettey": "malheureusement",
            "narrowly misses": "rate de peu",
            "barely misses": "rate de justesse",
            "just misses": "rate de peu",
            "accidentally": "accidentellement",
            "intentionally": "intentionnellement",
            "deliberately": "délibérément",
            "purposely": "volontairement",
            "consciously": "consciemment",
            "unconsciously": "inconsciemment",
            "automatically": "automatiquement",
            "manually": "manuellement",
            "naturally": "naturellement",
            "artificially": "artificiellement",
            "synthetically": "synthétiquement",
            "genuinely": "sincèrement",
            "authentically": "authentiquement",
            "truly": "vraiment",
            "really": "vraiment",
            "actually": "en fait",
            "literally": "littéralement",
            "figuratively": "figurativement",
            "metaphorically": "métaphoriquement",
            "symbolically": "symboliquement",
            "ironically": "ironiquement",
            "sarcastically": "sarcastiquement",
            "humorously": "avec humour",
            "seriously": "sérieusement",
            "solemnly": "solennellement",
            "formally": "formellement",
            "informally": "informellement",
            "officially": "officiellement",
            "unofficially": "officieusement",
            "legally": "légalement",
            "illegally": "illégalement",
            "rightfully": "à juste titre",
            "wrongfully": "à tort",
            "justly": "justement",
            "unjustly": "injustement",
            "fairly": "équitablement",
            "unfairly": "injustement",
            "equally": "également",
            "unequally": "inégalement",
            "evenly": "uniformément",
            "unevenly": "irrégulièrement",
            "proportionally": "proportionnellement",
            "disproportionally": "disproportionnellement",
            "appropriately": "approprié",
            "inappropriately": "inapproprié",
            "suitably": "convenablement",
            "unsuitably": "inconvenablement",
            "properly": "correctement",
            "improperly": "incorrectement",
            "correctly": "correctement",
            "incorrectly": "incorrectement",
            "accurately": "précisément",
            "inaccurately": "imprécisément",
            "precisely": "précisément",
            "imprecisely": "imprécisément",
            "exactly": "exactement",
            "approximately": "approximativement",
            "roughly": "approximativement",
            "closely": "étroitement",
            "loosely": "lâchement",
            "tightly": "fermement",
            "firmly": "fermement",
            "securely": "en sécurité",
            "safely": "en sécurité",
            "dangerously": "dangereusement",
            "riskily": "de façon risquée",
            "cautiously": "prudemment",
            "boldly": "audacieusement",
            "bravely": "courageusement",
            "courageously": "courageusement",
            "fearlessly": "sans peur",
            "cowardly": "lâchement",
            "timidly": "timidement",
            "shyly": "timidement",
            "confidently": "avec confiance",
            "proudly": "fièrement",
            "humbly": "humblement",
            "modestly": "modestement",
            "arrogantly": "arrogamment",
            "smugly": "avec suffisance",
            "selfishly": "égoïstement",
            "generously": "généreusement",
            "kindly": "gentiment",
            "cruelly": "cruellement",
            "meanly": "méchamment",
            "nicely": "gentiment",
            "pleasantly": "agréablement",
            "unpleasantly": "désagréablement",
            "agreeably": "agréablement",
            "disagreeably": "désagréablement",
            "favorably": "favorablement",
            "unfavorably": "défavorablement",
            "positively": "positivement",
            "negatively": "négativement",
            "optimistically": "avec optimisme",
            "pessimistically": "avec pessimisme",
            "hopefully": "avec espoir",
            "hopelessly": "sans espoir",
            "cheerfully": "joyeusement",
            "sadly": "tristement",
            "happily": "joyeusement",
            "unhappily": "malheureusement",
            "joyfully": "joyeusement",
            "sorrowfully": "tristement",
            "excitedly": "avec excitation",
            "calmly": "calmement",
            "peacefully": "paisiblement",
            "angrily": "avec colère",
            "furiously": "furieusement",
            "irritably": "avec irritation",
            "patiently": "patiemment",
            "impatiently": "impatiemment",
            "tolerantly": "avec tolérance",
            "intolerantly": "avec intolérance",
            "understandingly": "avec compréhension",
            "misunderstandingly": "avec incompréhension",
            "sympathetically": "avec sympathie",
            "unsympathetically": "sans sympathie",
            "compassionately": "avec compassion",
            "coldly": "froidement",
            "warmly": "chaleureusement",
            "lovingly": "avec amour",
            "hatefully": "avec haine",
            "affectionately": "affectueusement",
            "hostilely": "avec hostilité",
            "friendly": "amicalement",
            "unfriendly": "peu amicalement",
            "politely": "poliment",
            "rudely": "grossièrement",
            "respectfully": "respectueusement",
            "disrespectfully": "irrespectueusement",
            "honorably": "honorablement",
            "dishonorably": "malhonnêtement",
            "nobly": "noblement",
            "ignobly": "ignoblement",
            "dignifiedly": "dignement",
            "undignifiedly": "sans dignité",
            "gracefully": "gracieusement",
            "ungracefully": "sans grâce",
            "elegantly": "élégamment",
            "inelegantly": "sans élégance",
            "beautifully": "magnifiquement",
            "uglily": "laidement",
            "attractively": "de façon attrayante",
            "unattractively": "de façon peu attrayante",
            "appealingly": "de façon attirante",
            "unappealingly": "de façon peu attirante",
            "charmingly": "avec charme",
            "uncharmingly": "sans charme",
            "pleasingly": "agréablement",
            "displeasingly": "désagréablement",
            "satisfyingly": "de façon satisfaisante",
            "unsatisfyingly": "de façon insatisfaisante",
            "successfully": "avec succès",
            "unsuccessfully": "sans succès",
            "victoriously": "victorieusement",
            "defeatedly": "en défaite",
            "triumphantly": "triomphalement",
            "miserably": "misérablement",
            "gloriously": "glorieusement",
            "shamefully": "honteusement",
            "proudly": "fièrement",
            "ashamedly": "avec honte",
            "confidently": "avec confiance",
            "uncertainly": "avec incertitude",
            "surely": "sûrement",
            "doubtfully": "avec doute",
            "trustingly": "avec confiance",
            "suspiciously": "avec suspicion",
            "believingly": "en croyant",
            "disbelievingly": "sans y croire",
            "hopefully": "avec espoir",
            "despairingly": "avec désespoir",
            
            # Verbes d'action restants
            "needs": "a besoin",
            "wants": "veut",
            "gets": "obtient",
            "goes": "va",
            "comes": "vient",
            "tries": "essaie",
            "stops": "s'arrête",
            "starts": "commence",
            "moves": "bouge",
            "walks": "marche",
            "runs": "court",
            "jumps": "saute",
            "climbs": "grimpe",
            "swims": "nage",
            "flies": "vole",
            "hides": "se cache",
            "shows": "montre",
            "gives": "donne",
            "takes": "prend",
            "makes": "fait",
            "breaks": "casse",
            "fixes": "répare",
            "builds": "construit",
            "loses": "perd",
            "wins": "gagne",
            "fails": "échoue",
            "succeeds": "réussit",
            "helps": "aide",
            "hurts": "blesse",
            "heals": "guérit",
            "saves": "sauve",
            "kills": "tue",
            "dies": "meurt",
            "lives": "vit",
            "born": "né(e)",
            "grows": "grandit",
            "ages": "vieillit",
            "changes": "change",
            "becomes": "devient",
            "remains": "reste",
            "stays": "reste",
            "leaves": "part",
            "arrives": "arrive",
            "returns": "retourne",
            "visits": "visite",
            "meets": "rencontre",
            "greets": "salue",
            "welcomes": "accueille",
            "invites": "invite",
            "accepts": "accepte",
            "rejects": "rejette",
            "refuses": "refuse",
            "denies": "nie",
            "admits": "admet",
            "confesses": "avoue",
            "lies": "ment",
            "tells": "dit",
            "says": "dit",
            "speaks": "parle",
            "talks": "parle",
            "whispers": "chuchote",
            "shouts": "crie",
            "screams": "hurle",
            "cries": "pleure",
            "laughs": "rit",
            "smiles": "sourit",
            "frowns": "fronce les sourcils",
            "grins": "sourit largement",
            "sighs": "soupire",
            "yawns": "bâille",
            "breathes": "respire",
            "pants": "halète",
            "gasps": "halète",
            "chokes": "s'étouffe",
            "coughs": "tousse",
            "sneezes": "éternue",
            "hiccups": "a le hoquet",
            "eats": "mange",
            "drinks": "boit",
            "swallows": "avale",
            "chews": "mâche",
            "bites": "mord",
            "licks": "lèche",
            "tastes": "goûte",
            "smells": "sent",
            "sniffs": "renifle",
            "hears": "entend",
            "listens": "écoute",
            "sees": "voit",
            "looks": "regarde",
            "watches": "observe",
            "observes": "observe",
            "notices": "remarque",
            "spots": "aperçoit",
            "searches": "cherche",
            "seeks": "cherche",
            "hunts": "chasse",
            "tracks": "traque",
            "follows": "suit",
            "chases": "poursuit",
            "trots": "trotte",
            "gallops": "galope",
            "crawls": "rampe",
            "leaps": "bondit",
            "dives": "plonge",
            "floats": "flotte",
            "sinks": "coule",
            "falls": "tombe",
            "rises": "se lève",
            "lifts": "soulève",
            "carries": "porte",
            "drags": "traîne",
            "pushes": "pousse",
            "pulls": "tire",
            "holds": "tient",
            "grasps": "saisit",
            "grabs": "attrape",
            "throws": "lance",
            "drops": "lâche",
            "places": "place",
            "puts": "met",
            "sets": "pose",
            "lays": "pose",
            "rests": "se repose",
            "sleeps": "dort",
            "dreams": "rêve",
            "wakes": "se réveille",
        }
        
        # Patterns pour préserver les codes du jeu
        self.game_code_pattern = r'\{[^}]+\}'
        self.variable_pattern = r'\b(p_l|r_c|s_c|n_c:\d+|c_n)\b'

    def detect_remaining_english(self, text: str) -> bool:
        """Détecte s'il reste des mots anglais dans le texte"""
        if not isinstance(text, str):
            return False
            
        # Vérifie les patterns d'anglais restant
        for pattern in self.remaining_english_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True
                
        # Vérifie aussi les mots dans le dictionnaire final
        for english_word in self.final_corrections.keys():
            if re.search(r'\b' + re.escape(english_word) + r'\b', text, re.IGNORECASE):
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

    def apply_final_corrections(self, text: str) -> str:
        """Applique les corrections finales pour un français pur"""
        if not isinstance(text, str) or not text.strip():
            return text
            
        # Préserver les codes du jeu
        preserved_text, placeholders = self.preserve_game_codes(text)
        
        # Appliquer les corrections finales
        corrected = preserved_text
        
        # Appliquer les corrections par ordre de longueur décroissante
        sorted_corrections = sorted(self.final_corrections.items(), 
                                  key=lambda x: len(x[0]), reverse=True)
        
        for english, french in sorted_corrections:
            # Remplacements avec word boundaries
            pattern = r'\b' + re.escape(english) + r'\b'
            corrected = re.sub(pattern, french, corrected, flags=re.IGNORECASE)
        
        # Restaurer les codes du jeu
        final_text = self.restore_game_codes(corrected, placeholders)
        
        return final_text

    def process_json_content(self, data: Any) -> Tuple[Any, bool]:
        """Traite récursivement le contenu JSON pour les corrections finales"""
        modified = False
        
        if isinstance(data, dict):
            for key, value in data.items():
                if key in ['text', 'intro_text', 'decline_text'] and isinstance(value, str):
                    if self.detect_remaining_english(value):
                        original = value
                        corrected = self.apply_final_corrections(value)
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
        print(f"🔍 Analyse finale du dossier: {self.patrols_dir}")
        
        json_files = list(self.patrols_dir.rglob("*.json"))
        print(f"📁 {len(json_files)} fichiers JSON trouvés")
        
        for file_path in json_files:
            self.stats['files_processed'] += 1
            if self.process_file(file_path):
                self.stats['files_modified'] += 1

    def print_statistics(self):
        """Affiche les statistiques finales"""
        print("\n" + "="*60)
        print("📊 STATISTIQUES FINALES VERSION 3.0 (FINALE)")
        print("="*60)
        print(f"📁 Fichiers traités: {self.stats['files_processed']}")
        print(f"✏️  Fichiers modifiés: {self.stats['files_modified']}")
        print(f"🔍 Résidus anglais détectés: {self.stats['mixed_texts_found']}")
        print(f"✅ Résidus anglais corrigés: {self.stats['mixed_texts_fixed']}")
        print(f"📈 Taux de réussite: {(self.stats['mixed_texts_fixed']/max(1, self.stats['mixed_texts_found']))*100:.1f}%")
        
        if self.stats['examples_before_after']:
            print("\n🔥 EXEMPLES AVANT/APRÈS (VERSION FINALE):")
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
    
    print("🚀 Démarrage de la correction FINALE des traductions de patrouilles...")
    print("🎯 Objectif: Éliminer les derniers résidus anglais")
    
    fixer = PatrolTranslationFixerFinal(patrols_dir)
    fixer.process_all_files()
    fixer.print_statistics()
    
    print("\n✨ Correction FINALE terminée!")

if __name__ == "__main__":
    main()