#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de finalisation pour nettoyer les derniers détails de traduction
"""

import json
import os
import re
from pathlib import Path
from typing import Dict, List, Any

class FinalCleanupTranslator:
    def __init__(self):
        # Nettoyages finaux phrase par phrase
        self.final_cleanups = {
            # Corrections de phrases mixtes anglais/français
            r"pour enseigner {PRONOUN/r_c/object} a few moves": "pour enseigner quelques mouvements à {PRONOUN/r_c/object}",
            r"for r_c pour ses jeux": "pour les jeux de r_c",
            r"for r_c": "pour r_c",
            r"pour visiter the guérisseur": "pour visiter le guérisseur",
            r"the guérisseur": "le guérisseur",
            r"the chef": "le chef",
            r"the lieutenant": "le lieutenant",
            r"the ancien": "l'ancien",
            r"the apprenti": "l'apprenti",
            r"the médiateur": "le médiateur",
            r"pour s'entraîner with": "pour s'entraîner avec",
            r"pour se battre": "pour se battre",
            r"pour chasser": "pour chasser",
            r"pour jouer": "pour jouer",
            r"pour attraper": "pour attraper",
            r"pour aider": "pour aider",
            r"pour apprendre": "pour apprendre",
            r"pour visiter": "pour visiter",
            r"pour manger": "pour manger",
            r"pour dormir": "pour dormir",
            
            # Corrections de mots anglais restants
            r"\bslays\b": "vainc",
            r"\bfor\b": "pour",
            r"\bwith\b": "avec",
            r"\band\b": "et",
            r"\bin\b": "dans",
            r"\bon\b": "sur",
            r"\bof\b": "de",
            r"\bto\b": "à",
            r"\bby\b": "par",
            r"\bat\b": "à",
            r"\bfrom\b": "de",
            r"\binto\b": "dans",
            r"\bafter\b": "après",
            r"\bbefore\b": "avant",
            r"\bduring\b": "pendant",
            r"\bunder\b": "sous",
            r"\bbehind\b": "derrière",
            r"\bnear\b": "près de",
            r"\baway\b": "loin",
            r"\baround\b": "autour",
            r"\bback\b": "arrière",
            r"\bover\b": "sur",
            r"\babout\b": "à propos de",
            
            # Expressions complexes
            r"ne veut pas parler à": "ne veut pas parler à",
            r"Ne veut pas": "Ne veut pas",
            r"Doesn't want to talk to": "Ne veut pas parler à",
            r"Don't want to": "Ne veux pas",
            r"Doesn't want to": "Ne veut pas",
            r"Can't wait to": "A hâte de",
            r"Can't": "Ne peut pas",
            
            # Temps et expressions temporelles
            r"l'autre jour": "l'autre jour",
            r"récemment": "récemment", 
            r"aujourd'hui": "aujourd'hui",
            r"ce soir": "ce soir",
            r"toute la journée": "toute la journée",
            r"son entraînement": "son entraînement",
            r"ses rêves": "ses rêves",
            r"ses jeux": "ses jeux",
            r"ses ordres": "ses ordres",
            r"ses histoires": "ses histoires",
            
            # Articles et prépositions
            r" de r_c": " de r_c",
            r" à r_c": " à r_c",
            r" avec r_c": " avec r_c",
            r" sur r_c": " sur r_c",
            r" dans r_c": " dans r_c",
            r" pour r_c": " pour r_c",
        }
        
        # Corrections spécifiques de fin
        self.specific_corrections = {
            # Phrases communes qui n'ont pas été bien traduites
            "A été en train de": "A été",
            "Est en train de": "Est", 
            "Se sent en train de": "Se sent",
            "Veut en train de": "Veut",
            "Pense en train de": "Pense",
            "Essaie en train de": "Essaie",
            
            # Corrections de connecteurs
            " de ": " de ",
            " du ": " du ",
            " des ": " des ",
            " le ": " le ",
            " la ": " la ",
            " les ": " les ",
            " un ": " un ",
            " une ": " une ",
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
    
    def clean_text(self, text: str) -> str:
        """Nettoie le texte final"""
        if not text or not isinstance(text, str):
            return text
        
        # Préserver les placeholders
        protected_text, placeholders = self.preserve_placeholders(text)
        
        # Appliquer les nettoyages finaux
        cleaned_text = protected_text
        
        # Corrections spécifiques d'abord
        for old, new in self.specific_corrections.items():
            cleaned_text = cleaned_text.replace(old, new)
        
        # Puis les expressions régulières
        for pattern, replacement in self.final_cleanups.items():
            cleaned_text = re.sub(pattern, replacement, cleaned_text, flags=re.IGNORECASE)
        
        # Nettoyer les espaces multiples
        cleaned_text = re.sub(r'\s+', ' ', cleaned_text).strip()
        
        # Restaurer les placeholders
        final_text = self.restore_placeholders(cleaned_text, placeholders)
        
        return final_text
    
    def clean_thought_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        """Nettoie une entrée de pensée complète"""
        if not isinstance(entry, dict):
            return entry
        
        # Copie de l'entrée
        cleaned_entry = entry.copy()
        
        # Nettoyer les pensées
        if "thoughts" in entry and isinstance(entry["thoughts"], list):
            cleaned_entry["thoughts"] = [
                self.clean_text(thought) for thought in entry["thoughts"]
            ]
        
        return cleaned_entry
    
    def clean_file(self, file_path: Path) -> tuple[bool, str, int, int]:
        """
        Nettoie un fichier JSON de pensées
        Retourne: (succès, message, nombre_entrées, nombre_pensées)
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if not isinstance(data, list):
                return False, f"Format inattendu dans {file_path}", 0, 0
            
            total_entries = len(data)
            total_thoughts = 0
            
            cleaned_data = []
            for entry in data:
                cleaned_entry = self.clean_thought_entry(entry)
                cleaned_data.append(cleaned_entry)
                
                # Compter les pensées
                if isinstance(cleaned_entry.get("thoughts"), list):
                    total_thoughts += len(cleaned_entry["thoughts"])
            
            # Sauvegarder le fichier nettoyé
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(cleaned_data, f, ensure_ascii=False, indent=4)
            
            return True, f"Nettoyé avec succès", total_entries, total_thoughts
            
        except Exception as e:
            return False, f"Erreur lors du nettoyage: {str(e)}", 0, 0
    
    def clean_all_files(self, thoughts_dir: Path) -> Dict[str, Any]:
        """Nettoie tous les fichiers JSON dans le répertoire thoughts"""
        stats = {
            "total_files": 0,
            "cleaned_files": 0,
            "failed_files": 0,
            "total_entries": 0,
            "total_thoughts": 0,
            "errors": [],
            "success_files": []
        }
        
        # Trouver tous les fichiers JSON
        json_files = list(thoughts_dir.rglob("*.json"))
        stats["total_files"] = len(json_files)
        
        print(f"🧹 Nettoyage final de {len(json_files)} fichiers JSON...")
        
        for file_path in json_files:
            print(f"🔧 Nettoyage de {file_path.relative_to(thoughts_dir)}...", end=" ")
            
            success, message, entries, thoughts = self.clean_file(file_path)
            
            if success:
                stats["cleaned_files"] += 1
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
    
    print("🧹 Début du nettoyage final des fichiers de pensées...")
    print(f"📂 Répertoire: {thoughts_dir}")
    print("=" * 60)
    
    cleaner = FinalCleanupTranslator()
    stats = cleaner.clean_all_files(thoughts_dir)
    
    print("=" * 60)
    print("📊 STATISTIQUES FINALES DU NETTOYAGE:")
    print(f"   Total fichiers trouvés: {stats['total_files']}")
    print(f"   ✅ Fichiers nettoyés: {stats['cleaned_files']}")
    print(f"   ❌ Fichiers échoués: {stats['failed_files']}")
    print(f"   📝 Total entrées traitées: {stats['total_entries']}")
    print(f"   💭 Total pensées nettoyées: {stats['total_thoughts']}")
    
    if stats['errors']:
        print("\n❌ ERREURS:")
        for error in stats['errors']:
            print(f"   {error}")
    
    print("\n🎉 Nettoyage final terminé!")

if __name__ == "__main__":
    main()