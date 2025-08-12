#!/usr/bin/env python3
"""
Script de correction automatique avancé pour remplacer 
tous les mots anglais par leurs équivalents français
"""

import json
import os
import re
from pathlib import Path
from collections import defaultdict

# Dictionnaire de traductions anglais -> français
TRANSLATIONS = {
    # Articles et déterminants
    'the': 'le/la/les',
    'a': 'un/une',
    'an': 'un/une', 
    'this': 'ce/cet/cette',
    'that': 'ce/cet/cette',
    'these': 'ces',
    'those': 'ceux/celles',
    
    # Pronoms
    'i': 'je',
    'you': 'tu/vous',
    'he': 'il',
    'she': 'elle', 
    'it': 'il/elle',
    'we': 'nous',
    'they': 'ils/elles',
    'me': 'moi',
    'him': 'lui',
    'her': 'elle',
    'us': 'nous',
    'them': 'eux/elles',
    'my': 'mon/ma/mes',
    'your': 'ton/ta/tes/votre/vos',
    'his': 'son/sa/ses',
    'hers': 'le sien/la sienne',
    'its': 'son/sa/ses',
    'our': 'notre/nos',
    'their': 'leur/leurs',
    
    # Verbes courants
    'is': 'est',
    'are': 'sont',
    'was': 'était',
    'were': 'étaient', 
    'has': 'a',
    'have': 'ont/avoir',
    'had': 'avait/avaient',
    'do': 'faire',
    'does': 'fait',
    'did': 'a fait',
    'will': 'va/aller',
    'would': 'voudrait',
    'can': 'peut',
    'could': 'pourrait',
    'should': 'devrait',
    'may': 'peut',
    'might': 'pourrait',
    'must': 'doit',
    'get': 'obtenir',
    'got': 'a obtenu',
    'give': 'donner',
    'gave': 'a donné',
    'take': 'prendre',
    'took': 'a pris',
    'make': 'faire',
    'made': 'a fait',
    'go': 'aller',
    'went': 'est allé',
    'come': 'venir',
    'came': 'est venu',
    'see': 'voir',
    'saw': 'a vu',
    'know': 'savoir',
    'knew': 'savait',
    'think': 'penser',
    'thought': 'a pensé',
    'want': 'vouloir',
    'wanted': 'voulait',
    'need': 'avoir besoin',
    'needed': 'avait besoin',
    'work': 'travailler',
    'worked': 'a travaillé',
    'look': 'regarder',
    'looked': 'a regardé',
    'find': 'trouver',
    'found': 'a trouvé',
    'use': 'utiliser',
    'used': 'a utilisé',
    'try': 'essayer',
    'tried': 'a essayé',
    'ask': 'demander',
    'asked': 'a demandé',
    'feel': 'sentir',
    'felt': 'a senti',
    'become': 'devenir',
    'became': 'est devenu',
    'leave': 'partir',
    'left': 'est parti',
    'put': 'mettre',
    'kept': 'a gardé',
    'tell': 'dire',
    'told': 'a dit',
    'seem': 'sembler',
    'seemed': 'semblait',
    'turn': 'tourner',
    'turned': 'a tourné',
    'start': 'commencer',
    'started': 'a commencé',
    'show': 'montrer',
    'showed': 'a montré',
    'hear': 'entendre',
    'heard': 'a entendu',
    'play': 'jouer',
    'played': 'a joué',
    'run': 'courir',
    'ran': 'a couru',
    'move': 'bouger',
    'moved': 'a bougé',
    'live': 'vivre',
    'lived': 'a vécu',
    'bring': 'apporter',
    'brought': 'a apporté',
    'happen': 'arriver',
    'happened': 'est arrivé',
    'write': 'écrire',
    'wrote': 'a écrit',
    'sit': 's\'asseoir',
    'sat': 's\'est assis',
    'stand': 'se tenir debout',
    'stood': 's\'est tenu debout',
    'lose': 'perdre',
    'lost': 'a perdu',
    'pay': 'payer',
    'paid': 'a payé',
    'meet': 'rencontrer',
    'met': 'a rencontré',
    'include': 'inclure',
    'included': 'a inclus',
    'continue': 'continuer',
    'continued': 'a continué',
    
    # Mots de liaison et prépositions
    'and': 'et',
    'or': 'ou',
    'but': 'mais',
    'if': 'si',
    'when': 'quand',
    'where': 'où',
    'why': 'pourquoi',
    'how': 'comment',
    'what': 'quoi/que',
    'who': 'qui',
    'with': 'avec',
    'without': 'sans',
    'for': 'pour',
    'from': 'de',
    'to': 'à',
    'in': 'dans',
    'on': 'sur',
    'at': 'à',
    'by': 'par',
    'of': 'de',
    'about': 'à propos de',
    'over': 'au-dessus',
    'under': 'sous',
    'through': 'à travers',
    'between': 'entre',
    'among': 'parmi',
    'during': 'pendant',
    'before': 'avant',
    'after': 'après',
    'while': 'pendant que',
    'until': 'jusqu\'à',
    'since': 'depuis',
    'because': 'parce que',
    'so': 'donc',
    'than': 'que',
    
    # Adverbes courants
    'not': 'ne... pas',
    'no': 'non',
    'yes': 'oui',
    'very': 'très',
    'too': 'trop',
    'also': 'aussi',
    'only': 'seulement',
    'just': 'juste',
    'still': 'encore',
    'already': 'déjà',
    'never': 'jamais',
    'always': 'toujours',
    'often': 'souvent',
    'sometimes': 'parfois',
    'usually': 'habituellement',
    'here': 'ici',
    'there': 'là',
    'now': 'maintenant',
    'then': 'alors',
    'today': 'aujourd\'hui',
    'yesterday': 'hier',
    'tomorrow': 'demain',
    'again': 'encore',
    'back': 'retour',
    'away': 'loin',
    'up': 'haut',
    'down': 'bas',
    'out': 'dehors',
    'off': 'éteint',
    'more': 'plus',
    'most': 'le plus',
    'much': 'beaucoup',
    'many': 'beaucoup',
    'few': 'peu',
    'little': 'petit',
    'less': 'moins',
    'all': 'tout',
    'some': 'quelques',
    'any': 'n\'importe',
    'each': 'chaque',
    'every': 'chaque',
    
    # Noms courants  
    'time': 'temps',
    'year': 'année',
    'day': 'jour',
    'week': 'semaine', 
    'month': 'mois',
    'hour': 'heure',
    'minute': 'minute',
    'moment': 'moment',
    'way': 'façon',
    'life': 'vie',
    'world': 'monde',
    'home': 'maison',
    'place': 'lieu',
    'work': 'travail',
    'school': 'école',
    'family': 'famille',
    'friend': 'ami',
    'people': 'gens',
    'person': 'personne',
    'man': 'homme',
    'woman': 'femme',
    'child': 'enfant',
    'children': 'enfants',
    'hand': 'main',
    'eye': 'œil',
    'head': 'tête',
    'face': 'visage',
    'body': 'corps',
    'water': 'eau',
    'food': 'nourriture',
    'house': 'maison',
    'car': 'voiture',
    'book': 'livre',
    'money': 'argent',
    'job': 'travail',
    'problem': 'problème',
    'question': 'question',
    'answer': 'réponse',
    'idea': 'idée',
    'story': 'histoire',
    'word': 'mot',
    'name': 'nom',
    'number': 'numéro',
    'part': 'partie',
    'group': 'groupe',
    'fact': 'fait',
    'thing': 'chose',
    'things': 'choses',
    'something': 'quelque chose',
    'nothing': 'rien',
    'anything': 'n\'importe quoi',
    'everything': 'tout',
    
    # Adjectifs courants
    'good': 'bon',
    'bad': 'mauvais',
    'great': 'formidable',
    'small': 'petit',
    'big': 'grand',
    'large': 'grand',
    'long': 'long',
    'short': 'court',
    'high': 'haut',
    'low': 'bas',
    'old': 'vieux',
    'new': 'nouveau',
    'young': 'jeune',
    'right': 'correct',
    'wrong': 'faux',
    'different': 'différent',
    'same': 'même',
    'important': 'important',
    'special': 'spécial',
    'possible': 'possible',
    'sure': 'sûr',
    'ready': 'prêt',
    'easy': 'facile',
    'hard': 'difficile',
    'free': 'libre',
    'full': 'plein',
    'empty': 'vide',
    'open': 'ouvert',
    'close': 'proche',
    'closed': 'fermé',
    'early': 'tôt',
    'late': 'tard',
    'next': 'suivant',
    'last': 'dernier',
    'first': 'premier',
    'second': 'deuxième',
    'third': 'troisième',
    'best': 'meilleur',
    'better': 'mieux',
    'worse': 'pire',
    'worst': 'le pire',
    'happy': 'heureux',
    'sad': 'triste',
    'angry': 'en colère',
    'surprised': 'surpris',
    'interested': 'intéressé',
    'worried': 'inquiet',
    'excited': 'excité',
    'tired': 'fatigué',
    'hungry': 'affamé',
    'thirsty': 'assoiffé',
    'hot': 'chaud',
    'cold': 'froid',
    'warm': 'chaud',
    'cool': 'frais',
    'nice': 'agréable',
    'beautiful': 'beau',
    'pretty': 'joli',
    'ugly': 'laid',
    'clean': 'propre',
    'dirty': 'sale',
    'quiet': 'silencieux',
    'loud': 'bruyant',
    'fast': 'rapide',
    'slow': 'lent',
    'strong': 'fort',
    'weak': 'faible',
    'safe': 'sûr',
    'dangerous': 'dangereux',
    'healthy': 'en bonne santé',
    'sick': 'malade',
    'dead': 'mort',
    'alive': 'vivant',
    'broken': 'cassé',
    'fixed': 'réparé',
    
    # Mots spécifiques au jeu
    'cat': 'chat',
    'cats': 'chats',
    'clan': 'clan',
    'clans': 'clans',
    'warrior': 'guerrier',
    'warriors': 'guerriers',
    'leader': 'chef',
    'medicine': 'médecine',
    'apprentice': 'apprenti',
    'kit': 'chaton',
    'kits': 'chatons',
    'elder': 'ancien',
    'elders': 'anciens',
    'patrol': 'patrouille',
    'patrols': 'patrouilles',
    'territory': 'territoire',
    'camp': 'camp',
    'border': 'frontière',
    'borders': 'frontières',
    'prey': 'proie',
    'hunt': 'chasse',
    'hunting': 'chasser',
    'gather': 'cueillir',
    'gathering': 'cueillette',
    'herbs': 'herbes',
    'herb': 'herbe',
    'mouse': 'souris',
    'mice': 'souris',
    'rabbit': 'lapin',
    'rabbits': 'lapins',
    'bird': 'oiseau',
    'birds': 'oiseaux',
    'fish': 'poisson',
    'forest': 'forêt',
    'tree': 'arbre',
    'trees': 'arbres',
    'river': 'rivière',
    'stream': 'ruisseau',
    'lake': 'lac',
    'mountain': 'montagne',
    'hill': 'colline',
    'valley': 'vallée',
    'meadow': 'prairie',
    'field': 'champ',
    'grass': 'herbe',
    'leaf': 'feuille',
    'leaves': 'feuilles',
    'flower': 'fleur',
    'flowers': 'fleurs',
    'stone': 'pierre',
    'stones': 'pierres',
    'rock': 'rocher',
    'rocks': 'rochers',
    'path': 'chemin',
    'wind': 'vent',
    'rain': 'pluie',
    'snow': 'neige',
    'sun': 'soleil',
    'moon': 'lune',
    'star': 'étoile',
    'stars': 'étoiles',
    'cloud': 'nuage',
    'clouds': 'nuages',
    'sky': 'ciel',
    'ground': 'sol',
    'earth': 'terre',
    'dirt': 'terre',
    'mud': 'boue',
    'sand': 'sable',
    'season': 'saison',
    'seasons': 'saisons',
    'spring': 'printemps',
    'summer': 'été',
    'autumn': 'automne',
    'fall': 'automne',
    'winter': 'hiver',
    'morning': 'matin',
    'afternoon': 'après-midi',
    'evening': 'soir',
    'night': 'nuit',
    'dawn': 'aube',
    'dusk': 'crépuscule',
    'battle': 'bataille',
    'fight': 'combat',
    'fighting': 'combattre',
    'attack': 'attaque',
    'attacking': 'attaquer',
    'defend': 'défendre',
    'defending': 'défense',
    'enemy': 'ennemi',
    'enemies': 'ennemis',
    'friend': 'ami',
    'friends': 'amis',
    'ally': 'allié',
    'allies': 'alliés',
    'injury': 'blessure',
    'injuries': 'blessures',
    'wound': 'blessure',
    'wounds': 'blessures',
    'pain': 'douleur',
    'hurt': 'mal',
    'hurting': 'souffrir',
    'heal': 'guérir',
    'healing': 'guérison',
    'illness': 'maladie',
    'disease': 'maladie',
    'poison': 'poison',
    'cure': 'remède',
    'strength': 'force',
    'power': 'pouvoir',
    'speed': 'vitesse',
    'skill': 'compétence',
    'skills': 'compétences',
    'training': 'formation',
    'train': 'entraîner',
    'learn': 'apprendre',
    'learning': 'apprentissage',
    'teach': 'enseigner',
    'teaching': 'enseignement',
    'mentor': 'mentor',
    'student': 'étudiant',
    'knowledge': 'connaissance',
    'wisdom': 'sagesse',
    'experience': 'expérience',
    'adventure': 'aventure',
    'journey': 'voyage',
    'dream': 'rêve',
    'dreams': 'rêves',
    'nightmare': 'cauchemar',
    'nightmares': 'cauchemars',
    'sleep': 'dormir',
    'sleeping': 'dormir',
    'wake': 'réveiller',
    'waking': 'réveil',
    'rest': 'repos',
    'resting': 'se reposer',
    'exhausted': 'épuisé',
    'eat': 'manger',
    'eating': 'manger',
    'drink': 'boire',
    'drinking': 'boire',
    'hunger': 'faim',
    'thirst': 'soif',
    'share': 'partager',
    'sharing': 'partage',
    'giving': 'donner',
    'taking': 'prendre',
    'love': 'amour',
    'loving': 'aimer',
    'like': 'aimer',
    'liking': 'aimer',
    'hate': 'haïr',
    'hating': 'haïr',
    'fear': 'peur',
    'fearing': 'craindre',
    'hope': 'espoir',
    'hoping': 'espérer',
    'trust': 'confiance',
    'trusting': 'faire confiance',
    'respect': 'respect',
    'respecting': 'respecter',
    'honor': 'honneur',
    'honoring': 'honorer',
    'loyalty': 'loyauté',
    'loyal': 'loyal',
    'brave': 'courageux',
    'bravery': 'bravoure',
    'courage': 'courage',
    'coward': 'lâche',
    'cowardly': 'lâche',
    'proud': 'fier',
    'pride': 'fierté',
    'shame': 'honte',
    'ashamed': 'honteux',
    'guilt': 'culpabilité',
    'guilty': 'coupable',
    'innocent': 'innocent',
    'blame': 'blâme',
    'responsibility': 'responsabilité',
    'responsible': 'responsable',
    'duty': 'devoir',
    'obligation': 'obligation',
    
    # Saisons du jeu
    'newleaf': 'nouvelle saison',
    'greenleaf': 'saison verte',
    'leaffall': 'chute des feuilles',
    'leafbare': 'saison froide',
    'leafbares': 'saisons froides',
    
    # Autres mots fréquents
    'without': 'sans',
    'born': 'né',
    'second': 'deuxième',
    'thoughts': 'pensées',
    'blood': 'sang',
    'broken': 'cassé',
    'goldenrod': 'verge d\'or',
    'mallow': 'mauve'
}

# Exceptions : ne pas traduire ces mots
EXCEPTIONS = {
    # Variables du jeu
    'p_l', 'app1', 'app2', 's_c', 'r_c', 'c_n', 'mentor', 'random_cat', 'm_c',
    'n_c', 'o_c', 'mur_c', 'lead_name', 'med_name', 'dep_name',
    # Formatage
    'pronoun', 'verb', 'adj', 'cap', 'subject', 'object', 'poss', 'ending',
    'are', 'is', 'have', 'has', 'were', 'was', 'decide', 'decides',
    'work', 'works', 'discover', 'discovers',
    # Noms propres
    'scaleclan', 'starclan',
    # Mots déjà en français ou codes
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
    'ceci', 'cela', 'ça', 'celui', 'celle', 'ceux', 'celles', 'eux',
    'nouveau', 'nouvelle', 'nouveaux', 'nouvelles', 'ancien', 'ancienne',
    'autour', 'avant', 'après', 'pendant', 'depuis', 'jusqu', 'vers', 'chez'
}

def should_translate_word(word):
    """Détermine si un mot doit être traduit"""
    word_lower = word.lower().strip('.,!?;:"\'()[]{}')
    
    # Ignorer les mots vides ou trop courts
    if len(word_lower) < 2:
        return False
    
    # Ignorer les exceptions
    if word_lower in EXCEPTIONS:
        return False
    
    # Ignorer les variables et formatage du jeu
    if any(pattern in word_lower for pattern in ['{', '}', '/', '_', '%']):
        return False
    
    # Vérifier si c'est un mot qui a une traduction
    return word_lower in TRANSLATIONS

def translate_word(word):
    """Traduit un mot anglais en français"""
    word_lower = word.lower().strip('.,!?;:"\'()[]{}')
    
    if word_lower in TRANSLATIONS:
        translation = TRANSLATIONS[word_lower]
        
        # Conserver la casse originale
        if word[0].isupper():
            if len(translation.split('/')) > 1:
                # Pour les traductions multiples, prendre la première option et capitaliser
                return translation.split('/')[0].capitalize()
            else:
                return translation.capitalize()
        else:
            # Pour les traductions multiples, prendre la première option
            if '/' in translation:
                return translation.split('/')[0]
            return translation
    
    return word

def fix_text_translation(text):
    """Corrige un texte en traduisant les mots anglais"""
    if not isinstance(text, str):
        return text
    
    # Diviser le texte en mots en préservant la ponctuation et les espaces
    words = re.findall(r'\S+', text)
    
    translated_words = []
    for word in words:
        if should_translate_word(word):
            translated_word = translate_word(word)
            translated_words.append(translated_word)
        else:
            translated_words.append(word)
    
    # Reconstituer le texte
    return ' '.join(translated_words)

def fix_json_file_translations(file_path):
    """Corrige un fichier JSON en traduisant les mots anglais"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        changes_made = 0
        
        def fix_recursive(obj):
            nonlocal changes_made
            if isinstance(obj, dict):
                for key, value in obj.items():
                    if isinstance(value, str):
                        fixed_value = fix_text_translation(value)
                        if fixed_value != value:
                            obj[key] = fixed_value
                            changes_made += 1
                    else:
                        fix_recursive(value)
            elif isinstance(obj, list):
                for i, item in enumerate(obj):
                    if isinstance(item, str):
                        fixed_item = fix_text_translation(item)
                        if fixed_item != item:
                            obj[i] = fixed_item
                            changes_made += 1
                    else:
                        fix_recursive(item)
        
        fix_recursive(data)
        
        if changes_made > 0:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"✅ {Path(file_path).name}: {changes_made} traductions appliquées")
        else:
            print(f"✅ {Path(file_path).name}: Aucune traduction nécessaire")
        
        return changes_made
    
    except Exception as e:
        print(f"❌ Erreur avec {file_path}: {e}")
        return 0

def main():
    """Fonction principale de correction automatique"""
    fr_dir = Path("/Users/eri1led/Perso/clangen/resources/lang/fr")
    
    total_changes = 0
    files_processed = 0
    files_changed = 0
    
    print("=== CORRECTION AUTOMATIQUE DES TEXTES ANGLAIS ===")
    print(f"Traitement de tous les fichiers dans: {fr_dir}")
    print()
    
    # Traiter tous les fichiers JSON
    for json_file in sorted(fr_dir.rglob("*.json")):
        files_processed += 1
        print(f"📝 Traitement de {json_file.relative_to(fr_dir)}...", end=" ")
        
        changes = fix_json_file_translations(json_file)
        total_changes += changes
        
        if changes > 0:
            files_changed += 1
    
    # Résumé
    print("\n" + "="*60)
    print("📊 RÉSUMÉ DE LA CORRECTION AUTOMATIQUE")
    print("="*60)
    print(f"Fichiers traités: {files_processed}")
    print(f"Fichiers modifiés: {files_changed}")
    print(f"Total de traductions: {total_changes}")
    
    if files_changed > 0:
        print(f"\n🎯 {files_changed} fichiers ont été mis à jour avec {total_changes} traductions")
    else:
        print("\n🎉 Aucune traduction supplémentaire nécessaire!")
    
    return total_changes

if __name__ == "__main__":
    main()