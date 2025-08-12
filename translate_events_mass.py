#!/usr/bin/env python3
"""
Script de traduction massive des événements JSON pour ClanGen
Traduit automatiquement tous les textes anglais vers le français
tout en préservant les codes de formatage
"""

import os
import json
import re
from pathlib import Path
from typing import Dict, Any, List, Tuple
import time

class EventTranslator:
    def __init__(self):
        # Dictionnaire de traductions pour les termes spécifiques à ClanGen
        self.translations = {
            # Status/Ranks
            "kitten": "chaton",
            "kit": "chaton", 
            "apprentice": "apprenti",
            "warrior": "guerrier",
            "deputy": "lieutenant", 
            "leader": "chef",
            "medicine cat": "guérisseur",
            "medicine cat apprentice": "guérisseur apprenti",
            "mediator": "médiateur",
            "mediator apprentice": "médiateur apprenti",
            "elder": "ancien",
            
            # Ages
            "newborn": "nouveau-né",
            "adolescent": "adolescent",
            "young adult": "jeune adulte", 
            "adult": "adulte",
            "senior adult": "adulte âgé",
            "senior": "ancien",
            
            # General terms
            "clan": "clan",
            "Clan": "Clan",
            "StarClan": "Clan des Étoiles",
            "moon": "lune",
            "moons": "lunes",
            "greenleaf": "saison verte",
            "leaf-fall": "saison des feuilles",
            "leaf-bare": "saison froide", 
            "newleaf": "nouvelle saison",
            
            # Common phrases patterns
            r"\bcan't\b": "ne peut pas",
            r"\bwon't\b": "ne veut pas",
            r"\bisn't\b": "n'est pas",
            r"\baren't\b": "ne sont pas",
            r"\bwasn't\b": "n'était pas",
            r"\bweren't\b": "n'étaient pas",
            r"\bhasn't\b": "n'a pas",
            r"\bhaven't\b": "n'ont pas",
            r"\bhadn't\b": "n'avaient pas",
            r"\bdoesn't\b": "ne fait pas",
            r"\bdon't\b": "ne font pas",
            r"\bdidn't\b": "n'ont pas fait",
        }
        
        # Traductions spécifiques pour les événements
        self.event_translations = {
            # Actions communes
            "killed": "tué",
            "died": "mort",
            "dies": "meurt", 
            "injured": "blessé",
            "hurt": "blessé",
            "wounded": "blessé",
            "found": "trouvé",
            "lost": "perdu",
            "saved": "sauvé",
            "helped": "aidé",
            "attacked": "attaqué",
            "fought": "combattu",
            "hunted": "chassé",
            "caught": "attrapé",
            "escaped": "échappé",
            "returned": "revenu",
            "left": "parti",
            "joined": "rejoint",
            "met": "rencontré",
            "saw": "vu",
            "heard": "entendu",
            "said": "dit",
            "told": "raconté",
            "asked": "demandé",
            "answered": "répondu",
            "decided": "décidé",
            "chose": "choisi",
            "wanted": "voulu",
            "needed": "eu besoin",
            "tried": "essayé",
            "managed": "réussi",
            "failed": "échoué",
            "succeeded": "réussi",
            "fell": "tombé",
            "climbed": "grimpé",
            "jumped": "sauté",
            "ran": "couru",
            "walked": "marché",
            "slept": "dormi",
            "woke": "réveillé",
            "ate": "mangé",
            "drank": "bu",
            "played": "joué",
            "worked": "travaillé",
            "trained": "entraîné",
            "learned": "appris",
            "taught": "enseigné",
            "showed": "montré",
            "brought": "apporté",
            "gave": "donné",
            "took": "pris",
            "shared": "partagé",
            "kept": "gardé",
            "hid": "caché",
            "revealed": "révélé",
            "discovered": "découvert",
            "explored": "exploré",
            "searched": "cherché",
            "waited": "attendu",
            "stayed": "resté",
            "went": "allé",
            "came": "venu",
            "arrived": "arrivé",
            "approached": "approché",
            "followed": "suivi",
            "led": "mené",
            "guided": "guidé",
            "protected": "protégé",
            "defended": "défendu",
            "threatened": "menacé",
            "warned": "averti",
            "called": "appelé",
            "named": "nommé",
            "remembered": "souvenu",
            "forgot": "oublié",
            "dreamed": "rêvé",
            "wished": "souhaité",
            "hoped": "espéré",
            "feared": "craint",
            "loved": "aimé",
            "hated": "détesté",
            "liked": "aimé",
            "disliked": "pas aimé",
            "trusted": "fait confiance",
            "respected": "respecté",
            "admired": "admiré",
            "envied": "envié",
            "pitied": "eu pitié",
            "comforted": "réconforté",
            "consoled": "consolé",
            "encouraged": "encouragé",
            "supported": "soutenu",
            "congratulated": "félicité",
            "praised": "loué",
            "criticized": "critiqué",
            "scolded": "grondé",
            "punished": "puni",
            "rewarded": "récompensé",
            "thanked": "remercié",
            "apologized": "s'est excusé",
            "forgave": "pardonné",
            "accepted": "accepté",
            "refused": "refusé",
            "rejected": "rejeté",
            "agreed": "d'accord",
            "disagreed": "pas d'accord",
            "argued": "disputé",
            "quarreled": "querellé",
            "reconciled": "réconcilié",
            "made up": "réconcilié",
            
            # Lieux et environnement
            "forest": "forêt",
            "beach": "plage", 
            "desert": "désert",
            "mountains": "montagnes",
            "plains": "plaines",
            "wetlands": "marécages",
            "river": "rivière",
            "stream": "ruisseau",
            "lake": "lac",
            "pond": "étang",
            "tree": "arbre",
            "bush": "buisson",
            "rock": "rocher",
            "stone": "pierre",
            "cave": "grotte",
            "den": "tanière",
            "nest": "nid",
            "territory": "territoire",
            "border": "frontière",
            "camp": "camp",
            "clearing": "clairière",
            "path": "sentier",
            "trail": "piste",
            
            # Animaux et proies
            "mouse": "souris",
            "mice": "souris",
            "rat": "rat",
            "rabbit": "lapin",
            "squirrel": "écureuil",
            "bird": "oiseau",
            "fish": "poisson",
            "frog": "grenouille",
            "lizard": "lézard",
            "snake": "serpent",
            "fox": "renard",
            "badger": "blaireau",
            "dog": "chien",
            "wolf": "loup",
            "bear": "ours",
            "hawk": "faucon",
            "eagle": "aigle",
            "owl": "hibou",
            "crow": "corneille",
            "raven": "corbeau",
            
            # Conditions météo et temporelles
            "sunny": "ensoleillé",
            "rainy": "pluvieux", 
            "stormy": "orageux",
            "cloudy": "nuageux",
            "windy": "venteux",
            "cold": "froid",
            "hot": "chaud",
            "warm": "chaud",
            "cool": "frais",
            "day": "jour",
            "night": "nuit",
            "dawn": "aube",
            "dusk": "crépuscule",
            "morning": "matin",
            "afternoon": "après-midi",
            "evening": "soirée",
            "midnight": "minuit",
            "noon": "midi",
            
            # Émotions et états
            "happy": "heureux",
            "sad": "triste",
            "angry": "en colère",
            "scared": "effrayé",
            "worried": "inquiet",
            "excited": "excité",
            "proud": "fier",
            "ashamed": "honteux",
            "guilty": "coupable",
            "innocent": "innocent",
            "brave": "courageux",
            "cowardly": "lâche",
            "strong": "fort",
            "weak": "faible",
            "healthy": "en bonne santé",
            "sick": "malade",
            "tired": "fatigué",
            "energetic": "énergique",
            "lazy": "paresseux",
            "busy": "occupé",
            "bored": "ennuyé",
            "curious": "curieux",
            "interested": "intéressé",
            "confused": "confus",
            "surprised": "surpris",
            "shocked": "choqué",
            "amazed": "émerveillé",
            "impressed": "impressionné",
            "disappointed": "déçu",
            "relieved": "soulagé",
            "grateful": "reconnaissant",
            "jealous": "jaloux",
            "envious": "envieux",
            
            # Parties du corps
            "paw": "patte",
            "paws": "pattes",
            "claw": "griffe", 
            "claws": "griffes",
            "tail": "queue",
            "ear": "oreille",
            "ears": "oreilles",
            "eye": "œil",
            "eyes": "yeux",
            "nose": "nez",
            "mouth": "bouche",
            "teeth": "dents",
            "fang": "croc",
            "fangs": "crocs",
            "whiskers": "moustaches",
            "fur": "fourrure",
            "back": "dos",
            "belly": "ventre",
            "chest": "poitrine",
            "head": "tête",
            "neck": "cou",
            "leg": "patte",
            "legs": "pattes",
            "shoulder": "épaule",
            "hip": "hanche",
            
            # Actions spécifiques aux chats
            "purr": "ronronner",
            "purrs": "ronronne",
            "purring": "ronronnant",
            "meow": "miauler",
            "meows": "miaule", 
            "meowing": "miaulant",
            "hiss": "siffler",
            "hisses": "siffle",
            "hissing": "sifflant",
            "growl": "grogner",
            "growls": "grogne",
            "growling": "grognant",
            "yowl": "hurler",
            "yowls": "hurle",
            "yowling": "hurlant",
            "scratch": "griffer",
            "scratches": "griffe",
            "scratching": "griffant",
            "bite": "mordre",
            "bites": "mord",
            "biting": "mordant",
            "lick": "lécher",
            "licks": "lèche", 
            "licking": "léchant",
            "groom": "toiletter",
            "grooms": "toilette",
            "grooming": "toilettant",
            "stretch": "s'étirer",
            "stretches": "s'étire",
            "stretching": "s'étirant",
            "crouch": "s'accroupir",
            "crouches": "s'accroupit",
            "crouching": "s'accroupissant",
            "pounce": "bondir",
            "pounces": "bondit",
            "pouncing": "bondissant",
            "stalk": "traquer",
            "stalks": "traque",
            "stalking": "traquant",
            "hunt": "chasser",
            "hunts": "chasse",
            "hunting": "chassant",
        }
        
        self.stats = {
            'files_processed': 0,
            'files_translated': 0,
            'total_translations': 0,
            'errors': [],
            'examples_before_after': []
        }
    
    def is_english_text(self, text: str) -> bool:
        """Détermine si un texte est en anglais en cherchant des mots anglais communs"""
        if not isinstance(text, str) or len(text.strip()) < 3:
            return False
            
        # Mots anglais très communs qui indiquent que le texte est en anglais
        english_indicators = [
            r'\bthe\b', r'\band\b', r'\bor\b', r'\bof\b', r'\bto\b', r'\bin\b', r'\bis\b', 
            r'\bare\b', r'\bwas\b', r'\bwere\b', r'\bhave\b', r'\bhas\b', r'\bhad\b',
            r'\bwill\b', r'\bwould\b', r'\bshould\b', r'\bcould\b', r'\bmight\b',
            r'\bthis\b', r'\bthat\b', r'\bthese\b', r'\bthose\b', r'\bwith\b',
            r'\bfrom\b', r'\binto\b', r'\bonto\b', r'\bupon\b', r'\bafter\b',
            r'\bbefore\b', r'\bduring\b', r'\bwhile\b', r'\buntil\b', r'\bsince\b',
            r'\bbecause\b', r'\balthough\b', r'\bunless\b', r'\bwhen\b', r'\bwhere\b',
            r'\bwhy\b', r'\bhow\b', r'\bwhat\b', r'\bwho\b', r'\bwhom\b', r'\bwhose\b',
            r'\bwhich\b', r'\bthere\b', r'\bhere\b', r'\bnow\b', r'\bthen\b',
            r'\bvery\b', r'\bmuch\b', r'\bmany\b', r'\bmore\b', r'\bmost\b',
            r'\bsome\b', r'\bany\b', r'\ball\b', r'\bevery\b', r'\beach\b',
            r'\bothers?\b', r'\banother\b', r'\bsame\b', r'\bdifferent\b',
            r'\bgood\b', r'\bbad\b', r'\bbest\b', r'\bworst\b', r'\bbetter\b',
            r'\bworse\b', r'\bbig\b', r'\bsmall\b', r'\blong\b', r'\bshort\b',
            r'\bhigh\b', r'\blow\b', r'\bnew\b', r'\bold\b', r'\byoung\b',
            r'\'s\b', r'n\'t\b', r'\'re\b', r'\'ll\b', r'\'ve\b', r'\'d\b'
        ]
        
        # Compter les mots anglais trouvés
        english_word_count = 0
        for pattern in english_indicators:
            matches = re.findall(pattern, text, re.IGNORECASE)
            english_word_count += len(matches)
        
        # Si on trouve plusieurs mots anglais, c'est probablement un texte anglais
        return english_word_count >= 2

    def preserve_codes(self, text: str) -> Tuple[str, Dict[str, str]]:
        """Préserve les codes de formatage en les remplaçant par des placeholders"""
        codes = {}
        counter = 0
        
        # Pattern pour tous les codes de formatage ClanGen
        patterns = [
            r'\{PRONOUN/[^}]+\}',
            r'\{VERB/[^}]+\}',
            r'\{NAME/[^}]+\}',
            r'\b[a-z]_c\b',  # m_c, r_c, p_l, etc.
            r'\bp_l\b',
            r'\{[^}]+\}',  # autres codes entre accolades
        ]
        
        result_text = text
        for pattern in patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                placeholder = f"__CODE_{counter}__"
                codes[placeholder] = match
                result_text = result_text.replace(match, placeholder)
                counter += 1
        
        return result_text, codes

    def restore_codes(self, text: str, codes: Dict[str, str]) -> str:
        """Restaure les codes de formatage à partir des placeholders"""
        result = text
        for placeholder, original_code in codes.items():
            result = result.replace(placeholder, original_code)
        return result

    def translate_text(self, text: str) -> str:
        """Traduit un texte anglais vers le français en préservant les codes"""
        if not self.is_english_text(text):
            return text
            
        # Préserver les codes de formatage
        clean_text, codes = self.preserve_codes(text)
        
        # Appliquer les traductions
        translated = clean_text
        
        # D'abord les traductions exactes (mots entiers)
        for english, french in self.translations.items():
            if english.startswith(r'\b'):
                # C'est un pattern regex
                translated = re.sub(english, french, translated, flags=re.IGNORECASE)
            else:
                # Traduction exacte de mot
                translated = re.sub(r'\b' + re.escape(english) + r'\b', french, translated, flags=re.IGNORECASE)
        
        # Ensuite les traductions d'événements
        for english, french in self.event_translations.items():
            translated = re.sub(r'\b' + re.escape(english) + r'\b', french, translated, flags=re.IGNORECASE)
        
        # Traductions de phrases communes
        common_phrases = {
            r'can\'t keep this secret': 'ne peut plus garder ce secret',
            r'requests a Clan meeting': 'demande une réunion du Clan',
            r'reveals the terrible secret': 'révèle le terrible secret',
            r'kept;': 'gardé ;',
            r'killed': 'a tué',
            r'was killed': 'a été tué',
            r'has been killed': 'a été tué',
            r'died from': 'est mort de',
            r'died of': 'est mort de',
            r'was found dead': 'a été trouvé mort',
            r'found dead': 'trouvé mort',
            r'was injured': 'a été blessé',
            r'got injured': 'a été blessé', 
            r'became injured': 'a été blessé',
            r'was hurt': 'a été blessé',
            r'got hurt': 'a été blessé',
            r'went missing': 'a disparu',
            r'has gone missing': 'a disparu',
            r'was found': 'a été trouvé',
            r'has been found': 'a été trouvé',
            r'returned to': 'est revenu à',
            r'came back': 'est revenu',
            r'has returned': 'est revenu',
            r'joined the': 'a rejoint le',
            r'has joined': 'a rejoint',
            r'left the': 'a quitté le',
            r'has left': 'a quitté',
            r'decided to': 'a décidé de',
            r'chose to': 'a choisi de',
            r'wanted to': 'voulait',
            r'tried to': 'a essayé de',
            r'managed to': 'a réussi à',
            r'failed to': 'a échoué à',
            r'was able to': 'a pu',
            r'wasn\'t able to': 'n\'a pas pu',
            r'couldn\'t': 'ne pouvait pas',
            r'wouldn\'t': 'ne voulait pas',
        }
        
        for english_phrase, french_phrase in common_phrases.items():
            translated = re.sub(english_phrase, french_phrase, translated, flags=re.IGNORECASE)
        
        # Restaurer les codes
        final_text = self.restore_codes(translated, codes)
        
        # Nettoyer les espaces multiples
        final_text = re.sub(r'\s+', ' ', final_text).strip()
        
        return final_text

    def translate_json_value(self, value: Any, path: str = "") -> Tuple[Any, bool]:
        """Traduit récursivement les valeurs dans un objet JSON"""
        translated_something = False
        
        if isinstance(value, dict):
            result = {}
            for key, val in value.items():
                new_val, did_translate = self.translate_json_value(val, f"{path}.{key}")
                result[key] = new_val
                if did_translate:
                    translated_something = True
            return result, translated_something
            
        elif isinstance(value, list):
            result = []
            for i, item in enumerate(value):
                new_item, did_translate = self.translate_json_value(item, f"{path}[{i}]")
                result.append(new_item)
                if did_translate:
                    translated_something = True
            return result, translated_something
            
        elif isinstance(value, str):
            # Champs qui contiennent du texte à traduire
            text_fields = [
                'event_text', 'intro_text', 'decline_text', 'success_text',
                'fail_text', 'text', 'reg_death', 'involved_text',
                'other_clan_text', 'reputation_text', 'interaction_text'
            ]
            
            # Vérifier si ce champ doit être traduit
            field_name = path.split('.')[-1] if '.' in path else path
            
            if any(field in field_name for field in text_fields) or self.is_english_text(value):
                original = value
                translated = self.translate_text(value)
                if translated != original:
                    # Enregistrer un exemple
                    if len(self.stats['examples_before_after']) < 10:
                        self.stats['examples_before_after'].append({
                            'path': path,
                            'before': original[:200] + ('...' if len(original) > 200 else ''),
                            'after': translated[:200] + ('...' if len(translated) > 200 else '')
                        })
                    self.stats['total_translations'] += 1
                    return translated, True
            
            return value, False
        else:
            return value, False

    def translate_file(self, file_path: Path) -> bool:
        """Traduit un fichier JSON"""
        try:
            self.stats['files_processed'] += 1
            
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Traduire le contenu
            translated_data, was_translated = self.translate_json_value(data, str(file_path.name))
            
            if was_translated:
                # Sauvegarder le fichier traduit
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(translated_data, f, ensure_ascii=False, indent=2)
                
                self.stats['files_translated'] += 1
                print(f"✅ Traduit: {file_path.relative_to(Path.cwd())}")
                return True
            else:
                print(f"⏭️  Déjà traduit: {file_path.relative_to(Path.cwd())}")
                return False
                
        except Exception as e:
            error_msg = f"Erreur avec {file_path}: {str(e)}"
            self.stats['errors'].append(error_msg)
            print(f"❌ {error_msg}")
            return False

    def translate_directory(self, events_dir: Path):
        """Traduit tous les fichiers JSON dans le dossier events et ses sous-dossiers"""
        if not events_dir.exists():
            print(f"❌ Le dossier {events_dir} n'existe pas!")
            return
        
        print(f"🔄 Traduction de tous les fichiers dans {events_dir}")
        print("="*60)
        
        # Parcourir tous les fichiers JSON récursivement
        json_files = list(events_dir.rglob("*.json"))
        print(f"📁 {len(json_files)} fichiers JSON trouvés")
        print()
        
        start_time = time.time()
        
        for json_file in json_files:
            self.translate_file(json_file)
        
        end_time = time.time()
        
        # Afficher les statistiques
        print("\n" + "="*60)
        print("📊 STATISTIQUES DE TRADUCTION")
        print("="*60)
        print(f"Fichiers traités: {self.stats['files_processed']}")
        print(f"Fichiers traduits: {self.stats['files_translated']}")
        print(f"Traductions totales: {self.stats['total_translations']}")
        print(f"Erreurs: {len(self.stats['errors'])}")
        print(f"Temps d'exécution: {end_time - start_time:.2f}s")
        
        if self.stats['errors']:
            print(f"\n❌ ERREURS ({len(self.stats['errors'])}):")
            for error in self.stats['errors']:
                print(f"  - {error}")
        
        if self.stats['examples_before_after']:
            print(f"\n🔄 EXEMPLES DE TRADUCTIONS:")
            for i, example in enumerate(self.stats['examples_before_after'], 1):
                print(f"\n{i}. {example['path']}:")
                print(f"   AVANT: {example['before']}")
                print(f"   APRÈS: {example['after']}")
        
        print(f"\n✅ Traduction terminée!")
        print(f"🎯 {self.stats['files_translated']}/{self.stats['files_processed']} fichiers traduits")

if __name__ == "__main__":
    events_directory = Path("/Users/eri1led/Perso/clangen/resources/lang/fr/events")
    
    translator = EventTranslator()
    translator.translate_directory(events_directory)