"""Offline-first CSV/JSON storage for match data and collections."""

from __future__ import annotations

import csv
import json
import os
from datetime import datetime
from typing import List, Optional

from .models import Match, Opponent, PlayerCollection
from .card_database import get_card


def _ensure_dir(path: str) -> None:
    """Ensure the parent directory of *path* exists."""
    parent = os.path.dirname(path)
    if parent and not os.path.exists(parent):
        os.makedirs(parent, exist_ok=True)


def export_match_to_csv(match: Match, filepath: str) -> None:
    """Append a single match to a CSV file (offline-first, append-only)."""
    _ensure_dir(filepath)
    file_exists = os.path.isfile(filepath) and os.path.getsize(filepath) > 0
    with open(filepath, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(
                [
                    "date",
                    "opponent_name",
                    "opponent_server",
                    "my_cards",
                    "opponent_cards",
                    "my_score",
                    "notes",
                ]
            )
        opponent_name = match.opponent.name
        opponent_server = match.opponent.server or ""
        # Cards are strings in frozenset; sort by name for deterministic output
        my_cards = "; ".join(sorted(match.my_cards, key=lambda c: c))
        opponent_cards_str = "; ".join(sorted(match.opponent_cards, key=lambda c: c))
        writer.writerow(
            [
                match.date.isoformat(),
                opponent_name,
                opponent_server,
                my_cards,
                opponent_cards_str,
                match.my_score,
                match.notes,
            ]
        )


def export_collection_to_csv(collection: PlayerCollection, filepath: str) -> None:
    """Export a player collection to CSV."""
    _ensure_dir(filepath)
    file_exists = os.path.isfile(filepath) and os.path.getsize(filepath) > 0
    with open(filepath, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["player_name", "collected_cards", "match_count"])
        collected = "; ".join(sorted(collection.collected_cards, key=lambda c: c))
        writer.writerow([collection.player_name, collected, len(collection.matches)])


def export_collection_to_json(collection: PlayerCollection, filepath: str) -> None:
    """Export a player collection to JSON."""
    _ensure_dir(filepath)
    data = {
        "player_name": collection.player_name,
        "collected_cards": [
            {"name": c, "element": None, "obtained_via": None}
            for c in sorted(collection.collected_cards, key=lambda c: c)
        ],
        "matches": [
            {
                "date": m.date.isoformat(),
                "opponent_name": m.opponent.name,
                "opponent_server": m.opponent.server or "",
                "my_cards": sorted(m.my_cards, key=lambda c: c),
                "opponent_cards": sorted(m.opponent_cards, key=lambda c: c),
                "my_score": m.my_score,
                "notes": m.notes,
            }
            for m in collection.matches
        ],
    }
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def import_matches_from_csv(filepath: str) -> list[Match]:
    """Import matches from a CSV file, returning a list of Match objects."""
    matches: list[Match] = []
    if not os.path.isfile(filepath):
        return matches
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            from datetime import datetime
            date = datetime.fromisoformat(row["date"])
            opponent = Opponent(name=row["opponent_name"], server=row["opponent_server"] or None)
            # Parse my cards - they're semicolon-separated names
            my_cards_names = [name.strip() for name in row["my_cards"].split("; ") if name.strip()]
            my_cards: frozenset[str] = frozenset(my_cards_names)
            # Parse opponent cards
            opp_cards_names = [name.strip() for name in row["opponent_cards"].split("; ") if name.strip()]
            opponent_cards: frozenset[str] = frozenset(opp_cards_names)
            match = Match(
                date=date,
                opponent=opponent,
                my_cards=my_cards,
                opponent_cards=opponent_cards,
                my_score=int(row["my_score"]),
                notes=row.get("notes", ""),
            )
            matches.append(match)
    return matches
