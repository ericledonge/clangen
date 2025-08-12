#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de traduction améliorée massive des fichiers JSON de pensées de Clangen
Traduit tous les fichiers de thoughts/ vers le français avec une meilleure logique
"""

import json
import os
import re
from pathlib import Path
from typing import Dict, List, Any

class ImprovedThoughtsTranslator:
    def __init__(self):
        # Dictionnaire complet de traductions phrase par phrase
        self.sentence_translations = {
            # Pensées générales - émotions
            "Is feeling quite lazy": "Se sent plutôt paresseux",
            "Is spending a considerable amount of time grooming": "Passe beaucoup de temps à faire sa toilette", 
            "Is looking forward to today": "A hâte de voir ce que cette journée lui réserve",
            "Is feeling down...": "Se sent déprimé...",
            "Is feeling down": "Se sent déprimé",
            "Is feeling happy!": "Se sent heureux !",
            "Is feeling happy": "Se sent heureux",
            "Is curious about other Clans": "Est curieux à propos des autres Clans",
            "Is feeling sassy today": "Se sent insolent aujourd'hui",
            "Is thinking about a message to send": "Réfléchit à un message à envoyer",
            "Is missing a loved one": "Un être cher lui manque",
            "Is hoping to meet with a medicine cat soon": "Espère rencontrer bientôt un guérisseur",
            "Is watching over the Clan": "Veille sur le Clan",
            "Is worried about the Clan": "S'inquiète pour le Clan",
            "Is relaxing in the sun": "Se détend au soleil",
            "Is wondering about Twolegs": "Se demande à propos des Bipèdes",
            "Is exploring StarClan": "Explore le Clan des Étoiles",
            "Is sad seeing how the Clan has changed": "Est triste de voir comment le Clan a changé",
            "Is sneezing on stardust": "Éternue sur la poussière d'étoile",
            "Is comforting another StarClan cat": "Console un autre chat du Clan des Étoiles",
            "Is judging a codebreaker": "Juge un briseur du code",
            
            # Actions avec les chatons
            "Is watching over the kits": "Surveille les chatons",
            "Begrudgingly allows kits to play with {PRONOUN/m_c/poss} tail": "Permet à contrecœur aux chatons de jouer avec {PRONOUN/m_c/poss} queue",
            "Was roped into playing moss ball with the kits": "A été entraîné à jouer à la balle de mousse avec les chatons",
            "Is being begged by r_c to teach {PRONOUN/r_c/object} a few moves": "Se fait supplier par r_c de lui {PRONOUN/r_c/object} enseigner quelques mouvements",
            "Somehow got roped up in watching r_c for the day": "S'est retrouvé à surveiller r_c toute la journée",
            "Theatrically dies after r_c slays {PRONOUN/m_c/object}": "Fait semblant de mourir théâtralement après que r_c l'ait {PRONOUN/m_c/object} vaincu",
            "Has to pretend to be a captured warrior for r_c's games": "Doit faire semblant d'être un guerrier capturé pour les jeux de r_c",
            "Is pretending to be a big, evil warrior for r_c": "Fait semblant d'être un grand guerrier maléfique pour r_c",
            "Gave a badger ride to r_c, and is now being begged by more kittens to do the same": "A donné une promenade sur le dos à r_c, et se fait maintenant supplier par d'autres chatons de faire pareil",
            
            # Actions d'entraînement
            "Has the apprentices very engaged in a very, very tall tale": "Tient les apprentis captivés par une histoire incroyable",
            "Wants to be chosen as the new deputy": "Veut être choisi comme nouveau lieutenant",
            "Tries to set a good example for younger cats": "Essaie de donner un bon exemple aux jeunes chats",
            "Plans to visit the medicine cat": "Prévoit de rendre visite au guérisseur",
            "Is helping to escort the medicine cat to gather herbs": "Aide à escorter le guérisseur pour ramasser des herbes médicinales",
            "Is sparring with some Clanmates": "S'entraîne au combat avec des camarades de clan",
            "Wants to critique r_c's fighting techniques": "Veut critiquer les techniques de combat de r_c",
            "Wants to compliment r_c's fighting techniques": "Veut complimenter les techniques de combat de r_c",
            
            # Ambition et traits
            "Is boasting loudly about having defeated an enemy warrior on patrol the other day": "Se vante bruyamment d'avoir vaincu un guerrier ennemi en patrouille l'autre jour",
            "Made sure to wake up early to volunteer for the dawn patrol": "S'est assuré de se lever tôt pour se porter volontaire pour la patrouille de l'aube",
            "Has been catching the most prey on the latest hunting patrols": "A attrapé le plus de proies lors des dernières patrouilles de chasse",
            "Has been taking on extra patrols lately": "A pris des patrouilles supplémentaires récemment",
            "Sucks up to the leader and deputy by offering to lead every patrol": "Lèche les bottes du chef et du lieutenant en proposant de diriger chaque patrouille",
            "Sets out to catch five pieces of fresh-kill today": "Se fixe comme objectif d'attraper cinq pièces de gibier frais aujourd'hui",
            "Tries to emulate the leader's body language when talking to younger cats": "Essaie d'imiter le langage corporel du chef quand il parle aux jeunes chats",
            "Feels inadequate about being nothing more than an ordinary warrior": "Se sent inadéquat de n'être rien de plus qu'un guerrier ordinaire",
            
            # Garde et vigilance
            "Is dutifully standing guard outside of camp": "Monte fidèlement la garde à l'extérieur du camp",
            "Is going back to check on an old fox burrow {PRONOUN/m_c/subject} discovered yesterday, just to be safe": "Retourne vérifier un ancien terrier de renard qu'il {PRONOUN/m_c/subject} a découvert hier, par sécurité",
            "Coaches other warriors to take a more guarded stance for their technique": "Entraîne d'autres guerriers à adopter une position plus défensive dans leur technique",
            
            # Compassion et aide
            "Patiently waits for a rabbit to come out of its burrow, eventually catching it": "Attend patiemment qu'un lapin sorte de son terrier, finissant par l'attraper",
            "Offered to walk at the front of the patrol": "A proposé de marcher en tête de patrouille",
            "Volunteered for extra patrols": "S'est porté volontaire pour des patrouilles supplémentaires",
            "Volunteered for extra duties": "S'est porté volontaire pour des tâches supplémentaires",
            "Volunteered to stand guard of the camp": "S'est porté volontaire pour monter la garde du camp",
            "Shares the best hunting spots with the other warriors": "Partage les meilleurs coins de chasse avec les autres guerriers",
            
            # Mort et StarClan
            "Is surprised to find {PRONOUN/m_c/self} walking the stars of Silverpelt": "Est surpris de se retrouver {PRONOUN/m_c/self} marchant parmi les étoiles du Pelage d'Argent",
            "Is begging StarClan to send {PRONOUN/m_c/object} back": "Supplie le Clan des Étoiles de le {PRONOUN/m_c/object} renvoyer",
            "Is watching {PRONOUN/m_c/poss} own vigil": "Regarde {PRONOUN/m_c/poss} sa propre veillée",
            "Wants to comfort a Clanmate who is grieving over {PRONOUN/m_c/object}": "Veut consoler un camarade de clan qui pleure {PRONOUN/m_c/object}",
            "Is overwhelmed after meeting so many starry cats": "Est submergé après avoir rencontré tant de chats étoilés",
            "Regrets leaving {PRONOUN/m_c/poss} Clan without {PRONOUN/m_c/object}": "Regrette d'avoir quitté {PRONOUN/m_c/poss} son Clan sans lui {PRONOUN/m_c/object}",
            
            # Interactions sociales
            "Is sharing tongues with r_c": "Partage sa toilette avec r_c",
            "Has been spending time with r_c lately": "Passe du temps avec r_c récemment",
            "Is acting huffy at r_c": "Boude r_c",
            "Is sharing fresh-kill with r_c": "Partage le gibier frais avec r_c",
            "Is curious about r_c": "Est curieux à propos de r_c",
            "Is talking with r_c": "Discute avec r_c",
            "Doesn't want to talk to r_c": "Ne veut pas parler à r_c",
            "Is having a serious fight with r_c": "Se dispute sérieusement avec r_c",
            "Wants to spend more time with r_c": "Veut passer plus de temps avec r_c",
            "Is gossiping with r_c": "Bavarde avec r_c",
            
            # Observations et surveillance
            "Is watching over r_c": "Veille sur r_c",
            "Is curious about what r_c is doing": "Est curieux de ce que fait r_c",
            "Wants to send a message to r_c": "Veut envoyer un message à r_c",
            "Is currently walking in the dreams of r_c": "Marche actuellement dans les rêves de r_c",
            "Is proud of r_c": "Est fier de r_c",
            "Is disappointed in r_c": "Est déçu de r_c",
            "Wants to warn r_c": "Veut avertir r_c",
            "Has been following the growth of r_c": "Suit la croissance de r_c",
            "Is judging r_c": "Juge r_c"
        }
        
        # Dictionnaire de traduction pour le vocabulaire spécialisé
        self.vocabulary = {
            "StarClan": "Clan des Étoiles",
            "Dark Forest": "Forêt Sombre",
            "warrior": "guerrier",
            "warriors": "guerriers", 
            "apprentice": "apprenti",
            "apprentices": "apprentis",
            "elder": "ancien",
            "elders": "anciens",
            "medicine cat": "guérisseur",
            "medicine cats": "guérisseurs",
            "deputy": "lieutenant",
            "deputies": "lieutenants",
            "leader": "chef",
            "leaders": "chefs",
            "clan": "clan",
            "Clan": "Clan",
            "territory": "territoire",
            "territories": "territoires",
            "patrol": "patrouille",
            "patrols": "patrouilles",
            "fresh-kill": "gibier frais",
            "Clanmate": "camarade de clan",
            "Clanmates": "camarades de clan",
            "Twolegs": "Bipèdes",
            "Twoleg": "Bipède",
            "kittypet": "chat domestique",
            "kittypets": "chats domestiques",
            "loner": "solitaire",
            "loners": "solitaires",
            "rogue": "chat errant",
            "rogues": "chats errants",
            "exiled": "exilé",
            "kitten": "chaton",
            "kittens": "chatons",
            "newborn": "nouveau-né",
            "newborns": "nouveau-nés",
            "mediator": "médiateur",
            "mediators": "médiateurs",
            "former_Clancat": "ancien chat de clan",
            "Thunderpath": "Chemin du Tonnerre",
            "monster": "monstre",
            "monsters": "monstres",
            "Silverpelt": "Pelage d'Argent",
            "stardust": "poussière d'étoile",
            "vigil": "veillée",
            "ceremony": "cérémonie",
            "ceremonies": "cérémonies",
            "prophecy": "prophétie",
            "prophecies": "prophéties",
            "omen": "présage",
            "omens": "présages",
            "vision": "vision",
            "visions": "visions",
            "herbs": "herbes médicinales",
            "herb": "herbe médicinale",
            "moss ball": "balle de mousse",
            "badger": "blaireau",
            "badgers": "blaireaux",
            "fox": "renard",
            "foxes": "renards",
            "snake": "serpent",
            "snakes": "serpents",
            "rabbit": "lapin",
            "rabbits": "lapins",
            "mice": "souris",
            "mouse": "souris",
            "birds": "oiseaux",
            "bird": "oiseau",
            "tail": "queue",
            "tails": "queues",
            "paws": "pattes",
            "paw": "patte"
        }
        
        # Expressions communes en anglais -> français
        self.common_expressions = {
            r'\bto teach\b': 'pour enseigner',
            r'\bto learn\b': 'pour apprendre',
            r'\bto help\b': 'pour aider',
            r'\bto visit\b': 'pour visiter',
            r'\bto catch\b': 'pour attraper',
            r'\bto hunt\b': 'pour chasser',
            r'\bto train\b': 'pour s\'entraîner',
            r'\bto fight\b': 'pour se battre',
            r'\bto play\b': 'pour jouer',
            r'\bto sleep\b': 'pour dormir',
            r'\bto eat\b': 'pour manger',
            r'\bto run\b': 'pour courir',
            r'\bto walk\b': 'pour marcher',
            r'\bfor the day\b': 'toute la journée',
            r'\bfor a while\b': 'pendant un moment',
            r'\bfor now\b': 'pour l\'instant',
            r'\bthe other day\b': 'l\'autre jour',
            r'\bthe other night\b': 'l\'autre nuit',
            r'\blately\b': 'récemment',
            r'\brecently\b': 'récemment',
            r'\byesterday\b': 'hier',
            r'\btoday\b': 'aujourd\'hui',
            r'\btomorrow\b': 'demain',
            r'\btonight\b': 'ce soir',
            r'\bthis morning\b': 'ce matin',
            r'\bthis evening\b': 'ce soir',
            r'\'s games\b': ' pour ses jeux',
            r'\'s place\b': ' à sa place',
            r'\'s orders\b': ' ses ordres',
            r'\'s techniques\b': ' ses techniques',
            r'\'s stories\b': ' ses histoires',
            r'\'s dreams\b': ' ses rêves',
            r'\'s training\b': ' son entraînement',
            r'\'s life\b': ' sa vie',
            r'\'s death\b': ' sa mort'
        }
    
    def preserve_placeholders(self, text: str) -> tuple[str, dict]:
        """Extrait et préserve les placeholders avant traduction"""
        placeholders = {}
        counter = 0
        
        # Pattern pour capturer tous les types de placeholders
        patterns = [
            r'\{PRONOUN/[^}]+\}',
            r'\{VERB/[^}]+\}',
            r'\b[mrc]_c\b',
            r'\{[^}]+\}'
        ]
        
        protected_text = text
        for pattern in patterns:
            matches = list(re.finditer(pattern, protected_text))
            for match in reversed(matches):  # Reverse pour éviter les décalages d'index
                placeholder_key = f"__PLACEHOLDER_{counter}__"
                placeholders[placeholder_key] = match.group()
                protected_text = protected_text[:match.start()] + placeholder_key + protected_text[match.end():]
                counter += 1
        
        return protected_text, placeholders
    
    def restore_placeholders(self, text: str, placeholders: dict) -> str:
        """Restaure les placeholders après traduction"""
        restored_text = text
        for placeholder_key, original_value in placeholders.items():
            restored_text = restored_text.replace(placeholder_key, original_value)
        return restored_text
    
    def translate_text(self, text: str) -> str:
        """Traduit un texte en préservant les placeholders"""
        if not text or not isinstance(text, str):
            return text
        
        # Préserver les placeholders
        protected_text, placeholders = self.preserve_placeholders(text)
        
        # Étape 1: Traductions de phrases complètes
        translated_text = protected_text
        for english, french in self.sentence_translations.items():
            # Remplacer les placeholders dans les patterns de recherche aussi
            english_pattern = english
            for placeholder_key, original_value in placeholders.items():
                english_pattern = english_pattern.replace(original_value, placeholder_key)
            
            if english_pattern in translated_text:
                translated_text = translated_text.replace(english_pattern, french)
        
        # Étape 2: Expressions communes
        for pattern, replacement in self.common_expressions.items():
            translated_text = re.sub(pattern, replacement, translated_text, flags=re.IGNORECASE)
        
        # Étape 3: Vocabulaire spécialisé
        for english, french in self.vocabulary.items():
            # Utiliser des boundaries pour éviter les remplacements partiels
            pattern = r'\b' + re.escape(english) + r'\b'
            translated_text = re.sub(pattern, french, translated_text, flags=re.IGNORECASE)
        
        # Étape 4: Traductions de base pour les verbes/mots restants
        basic_translations = {
            r'\bIs\b': 'Est',
            r'\bWishes\b': 'Souhaite', 
            r'\bHopes\b': 'Espère',
            r'\bWants\b': 'Veut',
            r'\bTries\b': 'Essaie',
            r'\bPlans\b': 'Prévoit',
            r'\bFeels\b': 'Se sent',
            r'\bKnows\b': 'Sait',
            r'\bAsks\b': 'Demande',
            r'\bOffers\b': 'Propose',
            r'\bShares\b': 'Partage',
            r'\bWatches\b': 'Regarde',
            r'\bListens\b': 'Écoute',
            r'\bThinks\b': 'Pense',
            r'\bRegrets\b': 'Regrette',
            r'\bMisses\b': 'Manque de',
            r'\bCelebrates\b': 'Célèbre',
            r'\bCheered\b': 'A applaudi',
            r'\bVisited\b': 'A visité',
            r'\bSnuck\b': 'S\'est faufilé',
            r'\bLed\b': 'A mené',
            r'\bSends\b': 'Envoie',
            r'\bWhispers\b': 'Chuchote',
            r'\bLooks\b': 'Regarde',
            r'\bClings\b': 'S\'accroche',
            r'\bSobs\b': 'Sanglote',
            r'\bwith\b': 'avec',
            r'\bfrom\b': 'de',
            r'\babout\b': 'à propos de',
            r'\bover\b': 'sur',
            r'\binto\b': 'dans',
            r'\bafter\b': 'après',
            r'\bbefore\b': 'avant',
            r'\bduring\b': 'pendant',
            r'\bunder\b': 'sous',
            r'\bbehind\b': 'derrière',
            r'\bnear\b': 'près de',
            r'\baway\b': 'loin',
            r'\baround\b': 'autour'
        }
        
        for pattern, replacement in basic_translations.items():
            translated_text = re.sub(pattern, replacement, translated_text)
        
        # Restaurer les placeholders
        final_text = self.restore_placeholders(translated_text, placeholders)
        
        return final_text
    
    def translate_thought_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        """Traduit une entrée de pensée complète"""
        if not isinstance(entry, dict):
            return entry
        
        # Copie de l'entrée
        translated_entry = entry.copy()
        
        # Traduire les pensées
        if "thoughts" in entry and isinstance(entry["thoughts"], list):
            translated_entry["thoughts"] = [
                self.translate_text(thought) for thought in entry["thoughts"]
            ]
        
        return translated_entry
    
    def translate_file(self, file_path: Path) -> tuple[bool, str, int, int]:
        """
        Traduit un fichier JSON de pensées
        Retourne: (succès, message, nombre_entrées, nombre_pensées)
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if not isinstance(data, list):
                return False, f"Format inattendu dans {file_path}", 0, 0
            
            total_entries = len(data)
            total_thoughts = 0
            
            translated_data = []
            for entry in data:
                translated_entry = self.translate_thought_entry(entry)
                translated_data.append(translated_entry)
                
                # Compter les pensées
                if isinstance(translated_entry.get("thoughts"), list):
                    total_thoughts += len(translated_entry["thoughts"])
            
            # Sauvegarder le fichier traduit
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(translated_data, f, ensure_ascii=False, indent=4)
            
            return True, f"Traduit avec succès", total_entries, total_thoughts
            
        except Exception as e:
            return False, f"Erreur lors de la traduction: {str(e)}", 0, 0
    
    def translate_all_files(self, thoughts_dir: Path) -> Dict[str, Any]:
        """Traduit tous les fichiers JSON dans le répertoire thoughts"""
        stats = {
            "total_files": 0,
            "translated_files": 0,
            "failed_files": 0,
            "total_entries": 0,
            "total_thoughts": 0,
            "errors": [],
            "success_files": []
        }
        
        # Trouver tous les fichiers JSON
        json_files = list(thoughts_dir.rglob("*.json"))
        stats["total_files"] = len(json_files)
        
        print(f"🔍 Trouvé {len(json_files)} fichiers JSON à retraduire...")
        
        for file_path in json_files:
            print(f"📝 Retraduction de {file_path.relative_to(thoughts_dir)}...", end=" ")
            
            success, message, entries, thoughts = self.translate_file(file_path)
            
            if success:
                stats["translated_files"] += 1
                stats["total_entries"] += entries
                stats["total_thoughts"] += thoughts
                stats["success_files"].append(str(file_path.relative_to(thoughts_dir)))
                print(f"✅ {entries} entrées, {thoughts} pensées")
            else:
                stats["failed_files"] += 1
                stats["errors"].append(f"{file_path.relative_to(thoughts_dir)}: {message}")
                print(f"❌ {message}")
        
        return stats

def main():
    thoughts_dir = Path("/Users/eri1led/Perso/clangen/resources/lang/fr/thoughts")
    
    if not thoughts_dir.exists():
        print(f"❌ Répertoire non trouvé: {thoughts_dir}")
        return
    
    print("🚀 Début de la RE-traduction améliorée des fichiers de pensées...")
    print(f"📂 Répertoire: {thoughts_dir}")
    print("=" * 60)
    
    translator = ImprovedThoughtsTranslator()
    stats = translator.translate_all_files(thoughts_dir)
    
    print("=" * 60)
    print("📊 STATISTIQUES FINALES:")
    print(f"   Total fichiers trouvés: {stats['total_files']}")
    print(f"   ✅ Fichiers traduits: {stats['translated_files']}")
    print(f"   ❌ Fichiers échoués: {stats['failed_files']}")
    print(f"   📝 Total entrées traitées: {stats['total_entries']}")
    print(f"   💭 Total pensées traduites: {stats['total_thoughts']}")
    
    if stats['errors']:
        print("\n❌ ERREURS:")
        for error in stats['errors']:
            print(f"   {error}")
    
    print("\n🎉 Re-traduction améliorée terminée!")

if __name__ == "__main__":
    main()