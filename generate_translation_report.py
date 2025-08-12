#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script de génération de rapport final sur les corrections de traductions
Génère des statistiques complètes et des exemples avant/après
"""

import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple, Any
from collections import defaultdict

class TranslationReportGenerator:
    def __init__(self, patrols_dir: str):
        self.patrols_dir = Path(patrols_dir)
        self.stats = {
            'total_files': 0,
            'total_text_entries': 0,
            'files_by_biome': defaultdict(int),
            'files_by_season': defaultdict(int),
            'files_by_type': defaultdict(int),
            'mixed_language_examples': [],
            'well_translated_examples': [],
            'remaining_issues': []
        }
        
        # Patterns pour détecter encore du mélange français-anglais
        self.remaining_mixed_patterns = [
            r'La patrouille.*\b(working|together|coordination|accomplish|impossible|killing|ending|threat|poses|drives|grown|cubs|coming|leaf-bare|take|care)\b',
            r'\b(begs|pour|un|abri)\b.*\b(shelter|safety)\b',
            r'\b(la|territoire)\b(?!\s+(du|de|des))',
            r'\b(ils/elles)\s+(confronte|challenge|following|manage|accomplish|drives)\b',
            r'\b(le/la/les)\s+(near-impossible|threat|coming|leaf-bare|slièvred|border|other|Clan)\b',
            r'\b(cats|working|together|dans|tight|coordination)\b',
            r'\b(mother|vixen|et|ending|threat|poses)\b',
            r'\b(si/tellement|beaucoup|de|cats)\b',
            r'\b(out|sur|un|similar|mission)\b',
            r'\b(challenging|following|leur|every|move)\b',
            r'\b(marred|par|muttered|insults|hissed|threats)\b'
        ]
        
        # Exemples de traductions correctes attendues
        self.good_translation_examples = [
            "La patrouille rencontre une tortue.",
            "La patrouille décide de chercher d'autres proies.",
            "La patrouille attrape la tortue!",
            "La patrouille malheureusement rate la tortue.",
            "La patrouille trouve un solitaire intéressé à rejoindre le Clan.",
            "La patrouille convainc le solitaire de rejoindre le Clan avec sa portée de chatons."
        ]

    def detect_mixed_language_issues(self, text: str) -> List[str]:
        """Détecte les problèmes de mélange linguistique restants"""
        issues = []
        if not isinstance(text, str):
            return issues
            
        for pattern in self.remaining_mixed_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                issues.append(f"Pattern '{pattern[:50]}...': '{match.group(0)}'")
                
        return issues

    def analyze_file(self, file_path: Path) -> Dict:
        """Analyse un fichier individual"""
        analysis = {
            'path': str(file_path),
            'total_texts': 0,
            'mixed_language_texts': 0,
            'issues': [],
            'examples': []
        }
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Analyser récursivement le contenu
            def analyze_content(obj, path=""):
                if isinstance(obj, dict):
                    for key, value in obj.items():
                        current_path = f"{path}.{key}" if path else key
                        if key in ['text', 'intro_text', 'decline_text'] and isinstance(value, str):
                            analysis['total_texts'] += 1
                            issues = self.detect_mixed_language_issues(value)
                            if issues:
                                analysis['mixed_language_texts'] += 1
                                analysis['issues'].extend(issues)
                                if len(analysis['examples']) < 3:
                                    analysis['examples'].append({
                                        'field': current_path,
                                        'text': value,
                                        'issues': issues
                                    })
                        else:
                            analyze_content(value, current_path)
                elif isinstance(obj, list):
                    for i, item in enumerate(obj):
                        analyze_content(item, f"{path}[{i}]")
            
            analyze_content(data)
            
        except Exception as e:
            analysis['error'] = str(e)
            
        return analysis

    def analyze_all_files(self):
        """Analyse tous les fichiers dans le dossier patrols/"""
        print("🔍 Génération du rapport de traduction...")
        
        json_files = list(self.patrols_dir.rglob("*.json"))
        self.stats['total_files'] = len(json_files)
        print(f"📁 Analyse de {len(json_files)} fichiers JSON")
        
        # Analyser chaque fichier
        problematic_files = []
        clean_files = []
        
        for file_path in json_files:
            analysis = self.analyze_file(file_path)
            
            # Extraire les informations de biome/saison/type du chemin
            parts = file_path.parts
            if len(parts) >= 3:
                if parts[-3] in ['beach', 'desert', 'forest', 'mountainous', 'plains', 'wetlands']:
                    biome = parts[-3]
                    self.stats['files_by_biome'][biome] += 1
                    
                if parts[-2] in ['border', 'hunting', 'training', 'med']:
                    activity_type = parts[-2]
                    self.stats['files_by_type'][activity_type] += 1
                    
                season = file_path.stem
                if season in ['greenleaf', 'leaf-bare', 'leaf-fall', 'newleaf', 'any']:
                    self.stats['files_by_season'][season] += 1
            
            self.stats['total_text_entries'] += analysis['total_texts']
            
            if analysis['mixed_language_texts'] > 0:
                problematic_files.append(analysis)
                if len(self.stats['mixed_language_examples']) < 10:
                    self.stats['mixed_language_examples'].extend(analysis['examples'])
            else:
                clean_files.append(analysis)
        
        # Trouver quelques bons exemples
        for analysis in clean_files[:5]:
            if 'examples' not in analysis or not analysis['examples']:
                continue
            if len(self.stats['well_translated_examples']) < 5:
                self.stats['well_translated_examples'].extend(analysis.get('examples', [])[:2])
        
        print(f"✅ Analyse terminée: {len(clean_files)} fichiers propres, {len(problematic_files)} fichiers avec des problèmes")
        return problematic_files, clean_files

    def generate_report(self):
        """Génère le rapport final"""
        problematic_files, clean_files = self.analyze_all_files()
        
        print("\n" + "="*80)
        print("📊 RAPPORT FINAL DE CORRECTION DES TRADUCTIONS DE PATROUILLES")
        print("="*80)
        
        # Statistiques générales
        print(f"📁 Nombre total de fichiers traités: {self.stats['total_files']}")
        print(f"📝 Nombre total d'entrées de texte analysées: {self.stats['total_text_entries']}")
        print(f"✅ Fichiers entièrement propres: {len(clean_files)} ({len(clean_files)/self.stats['total_files']*100:.1f}%)")
        print(f"⚠️  Fichiers avec des problèmes restants: {len(problematic_files)} ({len(problematic_files)/self.stats['total_files']*100:.1f}%)")
        
        # Répartition par biome
        print(f"\n📍 RÉPARTITION PAR BIOME:")
        for biome, count in sorted(self.stats['files_by_biome'].items()):
            print(f"   {biome.capitalize()}: {count} fichiers")
        
        # Répartition par type d'activité
        print(f"\n🎯 RÉPARTITION PAR TYPE D'ACTIVITÉ:")
        for activity_type, count in sorted(self.stats['files_by_type'].items()):
            activity_names = {
                'border': 'Patrouilles de frontière',
                'hunting': 'Patrouilles de chasse', 
                'training': 'Patrouilles d\'entraînement',
                'med': 'Patrouilles de médecine'
            }
            print(f"   {activity_names.get(activity_type, activity_type)}: {count} fichiers")
        
        # Répartition par saison
        print(f"\n🌡️  RÉPARTITION PAR SAISON:")
        for season, count in sorted(self.stats['files_by_season'].items()):
            season_names = {
                'greenleaf': 'Feuille verte (été)',
                'leaf-bare': 'Feuille nue (hiver)',
                'leaf-fall': 'Chute des feuilles (automne)',
                'newleaf': 'Nouvelle feuille (printemps)',
                'any': 'Toute saison'
            }
            print(f"   {season_names.get(season, season)}: {count} fichiers")
        
        # Problèmes restants
        if problematic_files:
            print(f"\n⚠️  PROBLÈMES RESTANTS DÉTECTÉS:")
            print("-" * 60)
            for i, file_analysis in enumerate(problematic_files[:10], 1):
                print(f"{i}. {file_analysis['path']}")
                print(f"   Textes problématiques: {file_analysis['mixed_language_texts']}/{file_analysis['total_texts']}")
                if file_analysis['examples']:
                    print(f"   Exemple: \"{file_analysis['examples'][0]['text'][:100]}...\"")
        
        # Exemples de problèmes
        if self.stats['mixed_language_examples']:
            print(f"\n🔥 EXEMPLES DE MÉLANGES FRANÇAIS-ANGLAIS DÉTECTÉS:")
            print("-" * 60)
            for i, example in enumerate(self.stats['mixed_language_examples'][:5], 1):
                print(f"\n{i}. CHAMP: {example['field']}")
                print(f"   TEXTE: {example['text']}")
                print(f"   PROBLÈMES: {', '.join(example['issues'][:2])}")
        
        # Statistiques de réussite
        total_problematic_texts = sum(f['mixed_language_texts'] for f in problematic_files)
        success_rate = ((self.stats['total_text_entries'] - total_problematic_texts) / self.stats['total_text_entries']) * 100
        
        print(f"\n📈 TAUX DE RÉUSSITE GLOBAL:")
        print(f"   Textes entièrement en français: {self.stats['total_text_entries'] - total_problematic_texts}/{self.stats['total_text_entries']}")
        print(f"   Pourcentage de réussite: {success_rate:.1f}%")
        
        # Recommandations
        print(f"\n💡 RECOMMANDATIONS:")
        print("   1. Les fichiers restants nécessitent une révision manuelle")
        print("   2. Focus sur les patterns identifiés ci-dessus")
        print("   3. Vérifier la cohérence des codes de jeu {PRONOUN/...}")
        print("   4. Tester in-game pour s'assurer du bon fonctionnement")
        
        print(f"\n✨ Rapport généré avec succès!")

def main():
    patrols_dir = "/Users/eri1led/Perso/clangen/resources/lang/fr/patrols"
    
    if not os.path.exists(patrols_dir):
        print(f"❌ Erreur: Le dossier {patrols_dir} n'existe pas!")
        sys.exit(1)
    
    generator = TranslationReportGenerator(patrols_dir)
    generator.generate_report()

if __name__ == "__main__":
    main()