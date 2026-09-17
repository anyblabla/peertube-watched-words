#!/usr/bin/env python3
"""Valide watched-words.json au format PeerTube réel :

{
  "name": "Grossièretés",
  "actions": [
    {"type": "add", "word": "motclé", "createdAt": "..."},
    ...
  ]
}

Vérifie : JSON bien formé, mots non vides, pas de doublons (insensible à la
casse), casse cohérente (minuscules attendues, sauf sigles explicitement
tolérés), et présence des champs requis sur chaque action.

Usage : python scripts/validate_words.py watched-words.json
"""
import json
import sys

# Sigles/acronymes tolérés en majuscules malgré la règle "minuscules"
ALLOWED_UPPERCASE = {"FDP"}


def load_actions(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or "actions" not in data:
        raise ValueError(
            "Format inattendu : le fichier doit être un objet avec une clé 'actions'."
        )
    return data["actions"]


def main():
    if len(sys.argv) != 2:
        print("Usage : validate_words.py <fichier.json>")
        sys.exit(1)

    path = sys.argv[1]

    try:
        actions = load_actions(path)
    except json.JSONDecodeError as e:
        print(f"❌ JSON invalide : {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"❌ {e}")
        sys.exit(1)

    if not isinstance(actions, list):
        print("❌ 'actions' doit être une liste.")
        sys.exit(1)

    errors = []
    words = []
    for i, action in enumerate(actions):
        if not isinstance(action, dict):
            errors.append(f"Élément #{i} de 'actions' n'est pas un objet.")
            continue
        if action.get("type") not in ("add", "remove"):
            errors.append(f"Élément #{i} : type inconnu ou manquant ({action.get('type')!r}).")
        word = action.get("word")
        if not isinstance(word, str) or not word.strip():
            errors.append(f"Élément #{i} : champ 'word' manquant ou vide.")
            continue
        if "createdAt" not in action:
            errors.append(f"Élément #{i} ('{word}') : champ 'createdAt' manquant.")
        words.append(word)

    # Doublons insensibles à la casse et aux espaces
    seen = {}
    duplicates = []
    for word in words:
        key = word.strip().lower()
        if key in seen and seen[key] != word:
            duplicates.append((seen[key], word))
        seen.setdefault(key, word)
    if duplicates:
        pairs = ", ".join(f"'{a}' / '{b}'" for a, b in duplicates)
        errors.append(f"Doublons détectés (variantes de casse) : {pairs}")

    # Casse incohérente : mot ni entièrement en minuscules ni un sigle toléré
    bad_case = [
        w for w in words
        if w != w.lower() and w.upper() not in ALLOWED_UPPERCASE
    ]
    if bad_case:
        errors.append(
            "Mots pas entièrement en minuscules (et non listés dans ALLOWED_UPPERCASE) : "
            + ", ".join(sorted(set(bad_case)))
        )

    if errors:
        print("❌ Validation échouée :")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    print(f"✅ {len(words)} actions validées, aucun problème détecté.")


if __name__ == "__main__":
    main()
