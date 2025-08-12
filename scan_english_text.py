#!/usr/bin/env python3
"""
Script de détection complète de tous les textes anglais 
dans les fichiers de traduction française
"""

import json
import os
import re
from pathlib import Path
from collections import defaultdict

# Mots anglais très courants qui ne devraient PAS apparaître dans les textes français
ENGLISH_WORDS = {
    # Articles et déterminants
    'the', 'a', 'an', 'this', 'that', 'these', 'those',
    # Pronoms
    'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them',
    'my', 'your', 'his', 'hers', 'its', 'our', 'their',
    # Verbes courants
    'is', 'are', 'was', 'were', 'has', 'have', 'had', 'do', 'does', 'did',
    'will', 'would', 'can', 'could', 'should', 'may', 'might', 'must',
    'get', 'got', 'give', 'gave', 'take', 'took', 'make', 'made', 'go', 'went',
    'come', 'came', 'see', 'saw', 'know', 'knew', 'think', 'thought',
    'want', 'wanted', 'need', 'needed', 'work', 'worked', 'look', 'looked',
    'find', 'found', 'use', 'used', 'try', 'tried', 'ask', 'asked',
    'feel', 'felt', 'become', 'became', 'leave', 'left', 'put', 'kept',
    'tell', 'told', 'seem', 'seemed', 'turn', 'turned', 'start', 'started',
    'show', 'showed', 'hear', 'heard', 'play', 'played', 'run', 'ran',
    'move', 'moved', 'live', 'lived', 'bring', 'brought', 'happen', 'happened',
    'write', 'wrote', 'sit', 'sat', 'stand', 'stood', 'lose', 'lost',
    'pay', 'paid', 'meet', 'met', 'include', 'included', 'continue', 'continued',
    # Mots de liaison et prépositions
    'and', 'or', 'but', 'if', 'when', 'where', 'why', 'how', 'what', 'who',
    'with', 'without', 'for', 'from', 'to', 'in', 'on', 'at', 'by', 'of',
    'about', 'over', 'under', 'through', 'between', 'among', 'during',
    'before', 'after', 'while', 'until', 'since', 'because', 'so', 'than',
    # Adverbes courants  
    'not', 'no', 'yes', 'very', 'too', 'also', 'only', 'just', 'still',
    'already', 'never', 'always', 'often', 'sometimes', 'usually', 'here',
    'there', 'now', 'then', 'today', 'yesterday', 'tomorrow', 'again',
    'back', 'away', 'up', 'down', 'out', 'off', 'more', 'most', 'much',
    'many', 'few', 'little', 'less', 'all', 'some', 'any', 'each', 'every',
    # Noms courants
    'time', 'year', 'day', 'week', 'month', 'hour', 'minute', 'moment',
    'way', 'life', 'world', 'home', 'place', 'work', 'school', 'family',
    'friend', 'people', 'person', 'man', 'woman', 'child', 'children',
    'hand', 'eye', 'head', 'face', 'body', 'water', 'food', 'house',
    'car', 'book', 'money', 'job', 'problem', 'question', 'answer',
    'idea', 'story', 'word', 'name', 'number', 'part', 'group', 'fact',
    'thing', 'things', 'something', 'nothing', 'anything', 'everything',
    # Adjectifs courants
    'good', 'bad', 'great', 'small', 'big', 'large', 'long', 'short',
    'high', 'low', 'old', 'new', 'young', 'right', 'wrong', 'different',
    'same', 'important', 'special', 'possible', 'sure', 'ready', 'easy',
    'hard', 'free', 'full', 'empty', 'open', 'close', 'closed', 'early',
    'late', 'next', 'last', 'first', 'second', 'third', 'best', 'better',
    'worse', 'worst', 'happy', 'sad', 'angry', 'surprised', 'interested',
    'worried', 'excited', 'tired', 'hungry', 'thirsty', 'hot', 'cold',
    'warm', 'cool', 'nice', 'beautiful', 'pretty', 'ugly', 'clean',
    'dirty', 'quiet', 'loud', 'fast', 'slow', 'strong', 'weak', 'safe',
    'dangerous', 'healthy', 'sick', 'dead', 'alive', 'broken', 'fixed',
    # Mots spécifiques au contexte du jeu
    'cat', 'cats', 'clan', 'clans', 'warrior', 'warriors', 'leader',
    'medicine', 'apprentice', 'kit', 'kits', 'elder', 'elders',
    'patrol', 'patrols', 'territory', 'camp', 'border', 'borders',
    'prey', 'hunt', 'hunting', 'gather', 'gathering', 'herbs', 'herb',
    'mouse', 'mice', 'rabbit', 'rabbits', 'bird', 'birds', 'fish',
    'forest', 'tree', 'trees', 'river', 'stream', 'lake', 'mountain',
    'hill', 'valley', 'meadow', 'field', 'grass', 'leaf', 'leaves',
    'flower', 'flowers', 'stone', 'stones', 'rock', 'rocks', 'path',
    'wind', 'rain', 'snow', 'sun', 'moon', 'star', 'stars', 'cloud',
    'clouds', 'sky', 'ground', 'earth', 'dirt', 'mud', 'sand',
    'season', 'seasons', 'spring', 'summer', 'autumn', 'fall', 'winter',
    'morning', 'afternoon', 'evening', 'night', 'dawn', 'dusk',
    'battle', 'fight', 'fighting', 'attack', 'attacking', 'defend',
    'defending', 'enemy', 'enemies', 'friend', 'friends', 'ally', 'allies',
    'injury', 'injuries', 'wound', 'wounds', 'pain', 'hurt', 'hurting',
    'heal', 'healing', 'sick', 'illness', 'disease', 'poison', 'cure',
    'strength', 'power', 'speed', 'skill', 'skills', 'training', 'train',
    'learn', 'learning', 'teach', 'teaching', 'mentor', 'student',
    'knowledge', 'wisdom', 'experience', 'adventure', 'journey',
    'dream', 'dreams', 'nightmare', 'nightmares', 'sleep', 'sleeping',
    'wake', 'waking', 'rest', 'resting', 'tired', 'exhausted',
    'food', 'eat', 'eating', 'drink', 'drinking', 'hunger', 'thirst',
    'share', 'sharing', 'give', 'giving', 'take', 'taking',
    'love', 'loving', 'like', 'liking', 'hate', 'hating', 'fear',
    'fearing', 'hope', 'hoping', 'trust', 'trusting', 'respect',
    'respecting', 'honor', 'honoring', 'loyalty', 'loyal', 'brave',
    'bravery', 'courage', 'coward', 'cowardly', 'proud', 'pride',
    'shame', 'ashamed', 'guilt', 'guilty', 'innocent', 'blame',
    'responsibility', 'responsible', 'duty', 'obligation',
    # Expressions temporelles
    'newleaf', 'greenleaf', 'leaffall', 'leafbare', 'leafbares'
}

# Exceptions : mots qui peuvent légitimement apparaître dans du texte français
EXCEPTIONS = {
    # Variables et codes du jeu
    'p_l', 'app1', 'app2', 's_c', 'r_c', 'c_n', 'mentor', 'random_cat',
    # Formatage
    'pronoun', 'verb', 'cap', 'subject', 'object', 'poss',
    # Noms propres et variables
    'scaleclan', 'starclan',
    # Autres
    'ils', 'elles', 'il', 'elle', 'le', 'la', 'les', 'de', 'du', 'des',
    'et', 'ou', 'avec', 'sans', 'pour', 'par', 'dans', 'sur', 'sous',
    'à', 'au', 'aux', 'en', 'un', 'une', 'ce', 'cet', 'cette', 'ces',
    'son', 'sa', 'ses', 'leur', 'leurs', 'mon', 'ma', 'mes', 'ton', 'ta', 'tes',
    'notre', 'nos', 'votre', 'vos', 'qui', 'que', 'dont', 'où', 'quand',
    'comment', 'pourquoi', 'si', 'mais', 'donc', 'car', 'comme', 'ainsi',
    'alors', 'aussi', 'encore', 'déjà', 'toujours', 'jamais', 'souvent',
    'parfois', 'hier', 'aujourd', 'demain', 'maintenant', 'bientôt',
    'autant', 'beaucoup', 'peu', 'très', 'trop', 'plus', 'moins', 'assez',
    'tout', 'tous', 'toute', 'toutes', 'chaque', 'quelque', 'plusieurs',
    'aucun', 'aucune', 'nul', 'nulle', 'personne', 'rien', 'quelqu',
    'ceci', 'cela', 'ça', 'celui', 'celle', 'ceux', 'celles',
    'nouveau', 'nouvelle', 'nouveaux', 'nouvelles', 'ancien', 'ancienne',
    'premier', 'première', 'premiers', 'premières', 'dernier', 'dernière',
    'prochain', 'prochaine', 'grand', 'grande', 'grands', 'grandes',
    'petit', 'petite', 'petits', 'petites', 'bon', 'bonne', 'bons', 'bonnes',
    'mauvais', 'mauvaise', 'long', 'longue', 'longs', 'longues',
    'court', 'courte', 'courts', 'courtes', 'haut', 'haute', 'hauts', 'hautes',
    'bas', 'basse', 'jeune', 'jeunes', 'vieux', 'vieille', 'vieil',
    'important', 'importante', 'importants', 'importantes',
    'différent', 'différente', 'différents', 'différentes',
    'même', 'mêmes', 'autre', 'autres', 'tel', 'telle', 'tels', 'telles',
    'autour', 'avant', 'après', 'pendant', 'depuis', 'jusqu', 'vers', 'chez'
}

def is_english_word(word):
    """Détermine si un mot est probablement anglais"""
    word_lower = word.lower().strip('.,!?;:"\'()[]{}')
    
    # Ignorer les mots vides ou trop courts
    if len(word_lower) < 2:
        return False
    
    # Ignorer les exceptions
    if word_lower in EXCEPTIONS:
        return False
    
    # Ignorer les variables et formatage du jeu
    if any(pattern in word_lower for pattern in ['{', '}', 'pronoun/', 'verb/', '_']):
        return False
    
    # Vérifier si c'est un mot anglais courant
    return word_lower in ENGLISH_WORDS

def detect_english_in_text(text):
    """Détecte les mots anglais dans un texte"""
    if not isinstance(text, str):
        return []
    
    # Diviser le texte en mots
    words = re.findall(r'\b\w+\b', text)
    
    english_words = []
    for word in words:
        if is_english_word(word):
            english_words.append(word)
    
    return english_words

def scan_json_file(file_path):
    """Scanne un fichier JSON à la recherche de textes anglais"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        issues = []
        
        def scan_recursive(obj, path=""):
            if isinstance(obj, dict):
                for key, value in obj.items():
                    current_path = f"{path}.{key}" if path else key
                    if isinstance(value, str):
                        english_words = detect_english_in_text(value)
                        if english_words:
                            issues.append({
                                'path': current_path,
                                'text': value,
                                'english_words': english_words
                            })
                    else:
                        scan_recursive(value, current_path)
            elif isinstance(obj, list):
                for i, item in enumerate(obj):
                    scan_recursive(item, f"{path}[{i}]")
        
        scan_recursive(data)
        return issues
    
    except Exception as e:
        print(f"❌ Erreur avec {file_path}: {e}")
        return []

def main():
    """Fonction principale de scan complet"""
    fr_dir = Path("/Users/eri1led/Perso/clangen/resources/lang/fr")
    
    all_issues = defaultdict(list)
    total_issues = 0
    files_scanned = 0
    files_with_issues = 0
    
    print("=== SCAN COMPLET DES TEXTES ANGLAIS ===")
    print(f"Scanning dans: {fr_dir}")
    print()
    
    # Scanner tous les fichiers JSON
    for json_file in fr_dir.rglob("*.json"):
        files_scanned += 1
        print(f"📝 Scanning {json_file.relative_to(fr_dir)}...", end=" ")
        
        issues = scan_json_file(json_file)
        
        if issues:
            files_with_issues += 1
            all_issues[str(json_file)] = issues
            total_issues += len(issues)
            print(f"❌ {len(issues)} problèmes")
            
            # Afficher les premiers problèmes pour diagnostic
            for issue in issues[:3]:  # Limiter à 3 pour la lisibilité
                print(f"  🔍 {issue['path']}: {', '.join(issue['english_words'])}")
                print(f"    📄 {issue['text'][:80]}...")
            
            if len(issues) > 3:
                print(f"  ... et {len(issues) - 3} autres problèmes")
        else:
            print("✅ OK")
    
    # Résumé
    print("\n" + "="*60)
    print("📊 RÉSUMÉ DU SCAN")
    print("="*60)
    print(f"Fichiers scannés: {files_scanned}")
    print(f"Fichiers avec problèmes: {files_with_issues}")
    print(f"Total de problèmes: {total_issues}")
    
    if files_with_issues > 0:
        print(f"\n⚠️  {files_with_issues} fichiers nécessitent des corrections")
        
        # Top 10 des fichiers avec le plus de problèmes
        sorted_files = sorted(all_issues.items(), key=lambda x: len(x[1]), reverse=True)
        print("\n🔥 TOP 10 DES FICHIERS AVEC LE PLUS DE PROBLÈMES:")
        for i, (file_path, issues) in enumerate(sorted_files[:10], 1):
            file_name = Path(file_path).name
            print(f"{i:2d}. {file_name}: {len(issues)} problèmes")
    else:
        print("\n🎉 EXCELLENT! Aucun texte anglais détecté!")
    
    return all_issues, total_issues

if __name__ == "__main__":
    all_issues, total = main()