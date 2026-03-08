#!/usr/bin/env python3
"""
Hämtar alla moves + pokemon_moves från veekun/pokedex (GitHub) och
skriver data/moves.csv och data/pokemon_moves.csv i formatet som
backend förväntar sig.

Kör från projektroten: python scripts/fetch_moves_from_veekun.py
"""

import csv
import urllib.request
from pathlib import Path

BASE = "https://raw.githubusercontent.com/veekun/pokedex/master/pokedex/data/csv"
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)

def fetch_csv(name):
    url = f"{BASE}/{name}"
    with urllib.request.urlopen(url, timeout=30) as r:
        return list(csv.DictReader(r.read().decode("utf-8").splitlines()))

def main():
    print("Hämtar moves...")
    moves_rows = fetch_csv("moves.csv")
    print("Hämtar type_names...")
    type_names = fetch_csv("type_names.csv")
    print("Hämtar move_damage_classes...")
    damage_classes = fetch_csv("move_damage_classes.csv")
    print("Hämtar pokemon_moves...")
    pokemon_moves_rows = fetch_csv("pokemon_moves.csv")

    # type_id -> namn (engelska, local_language_id=9)
    type_map = {}
    for row in type_names:
        if row["local_language_id"] == "9":
            type_map[row["type_id"]] = row["name"]

    # damage_class_id -> category
    damage_map = { "1": "status", "2": "physical", "3": "special" }
    for row in damage_classes:
        damage_map[row["id"]] = row["identifier"]

    # Skriv moves.csv: id,name,type,category,power,accuracy,pp
    moves_out = []
    for r in moves_rows:
        type_id = r.get("type_id", "")
        dmg_id = r.get("damage_class_id", "")
        moves_out.append({
            "id": r["id"],
            "name": r["identifier"].replace("-", " ").title(),
            "type": type_map.get(type_id, "unknown"),
            "category": damage_map.get(dmg_id, "status"),
            "power": r.get("power") or "",
            "accuracy": r.get("accuracy") or "",
            "pp": r.get("pp", ""),
        })

    moves_path = DATA_DIR / "moves.csv"
    with open(moves_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "name", "type", "category", "power", "accuracy", "pp"])
        w.writeheader()
        w.writerows(moves_out)
    print(f"Skrev {len(moves_out)} moves till {moves_path}")

    # pokemon_moves: unika (pokemon_id, move_id)
    seen = set()
    pm_out = []
    for r in pokemon_moves_rows:
        key = (r["pokemon_id"], r["move_id"])
        if key in seen:
            continue
        seen.add(key)
        pm_out.append({"pokemon_id": r["pokemon_id"], "move_id": r["move_id"]})

    pm_path = DATA_DIR / "pokemon_moves.csv"
    with open(pm_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["pokemon_id", "move_id"])
        w.writeheader()
        w.writerows(pm_out)
    print(f"Skrev {len(pm_out)} pokemon–move-rader till {pm_path}")

if __name__ == "__main__":
    main()
