"""CLI entry point for FFXIV Triple Triad Card Tracker."""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime

from .models import Match, Opponent, PlayerCollection
from .card_database import ALL_CARDS, get_card
from .storage import export_match_to_csv, export_collection_to_csv, export_collection_to_json


CARD_NAMES = list(ALL_CARDS)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="triple-triad",
        description="Offline-first CLI for FFXIV Triple Triad card tracking",
    )
    sub = parser.add_subparsers(dest="command", required=False)

    # log-match subcommand
    log = sub.add_parser("log-match", help="Log a Triple Triad match")
    log.add_argument("--opponent", required=True, help="Opponent name")
    log.add_argument("--server", default=None, help="Server name (optional)")
    log.add_argument("--my-cards", required=True, help="Comma-separated card names")
    log.add_argument("--opp-cards", required=True, help="Opponent's card names")
    log.add_argument("--score", type=int, choices=range(6), required=True, help="Score 0-5")
    log.add_argument("--notes", default="", help="Optional notes")

    # view-collection subcommand
    sub.add_parser("view-collection", help="View your collected cards and stats")

    # export-csv subcommand
    sub.add_parser("export-csv", help="Export data to CSV")

    # export-json subcommand
    sub.add_parser("export-json", help="Export data to JSON")

    return parser


def _load_collection(db_path: str = "collection.json") -> PlayerCollection:
    """Load a PlayerCollection from JSON storage, or return empty one."""
    collection = PlayerCollection(player_name="Player")
    if os.path.isfile(db_path):
        try:
            with open(db_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            collection = PlayerCollection(player_name=data.get("player_name", "Player"))
            for cn in data.get("collected_cards", []):
                c = get_card(cn)
                if c:
                    collection.collected_cards.add(c)
            for md in data.get("matches", []):
                my_cards_list = md.get("my_cards", [])
                opp_cards_list = md.get("opponent_cards", [])
                my_cards = frozenset(my_cards_list)
                opp_cards = frozenset(opp_cards_list)
                opponent = Opponent(name=md.get("opponent_name", "Unknown"), server=md.get("opponent_server"))
                match = Match(
                    date=datetime.fromisoformat(md["date"]),
                    opponent=opponent,
                    my_cards=my_cards,
                    opponent_cards=opp_cards,
                    my_score=md["my_score"],
                    notes=md.get("notes", ""),
                )
                collection.add_match(match)
        except (json.JSONDecodeError, KeyError, TypeError):
            pass
    return collection


def _save_collection(collection: PlayerCollection, db_path: str = "collection.json") -> None:
    """Save a PlayerCollection to JSON storage."""
    data = {
        "player_name": collection.player_name,
        "collected_cards": [c for c in sorted(collection.collected_cards, key=lambda c: c)],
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
    _ensure_dir(db_path)
    with open(db_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _ensure_dir(path: str) -> None:
    """Ensure the parent directory of *path* exists."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def cmd_log_match(args: argparse.Namespace) -> int:
    """Handle the log-match command."""
    my_cards_names = [name.strip() for name in args.my_cards.split(",") if name.strip()]
    opponent_cards_names = [name.strip() for name in args.opp_cards.split(",") if name.strip()]
    my_cards = frozenset(my_cards_names)
    opponent_cards = frozenset(opponent_cards_names)

    opponent = Opponent(name=args.opponent, server=args.server)
    match = Match(
        date=datetime.now(),
        opponent=opponent,
        my_cards=my_cards,
        opponent_cards=opponent_cards,
        my_score=args.score,
        notes=args.notes,
    )

    collection = _load_collection()
    collection.add_match(match)
    _save_collection(collection)

    export_match_to_csv(match, "matches.csv")
    print(f"Match logged vs {args.opponent}: score {args.score}")
    return 0


def cmd_view_collection(collection: PlayerCollection) -> int:
    """Handle the view-collection command."""
    print(f"=== {collection.player_name}'s Triple Triad Collection ===")
    print(f"Collected: {len(collection.collected_cards)}/81")
    for card in sorted(collection.collected_cards, key=lambda c: c):
        print(f"  - {card}")

    if collection.matches:
        print(f"\nMatch history: {len(collection.matches)} matches")
        wins = collection.get_win_rate()
        losses = collection.get_loss_rate()
        print(f"Win rate: {wins:.1%}")
        print(f"Loss rate: {losses:.1%}")
    else:
        print("\nNo matches logged yet.")

    return 0


def cmd_export_csv(collection: PlayerCollection) -> int:
    """Handle the export-csv command."""
    export_collection_to_csv(collection, "collection.csv")
    print("Exported collection to collection.csv")
    return 0


def cmd_export_json(collection: PlayerCollection) -> int:
    """Handle the export-json command."""
    export_collection_to_json(collection, "collection.json")
    print("Exported collection to collection.json")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    collection = _load_collection()

    if args.command == "log-match":
        return cmd_log_match(args)
    elif args.command == "view-collection":
        return cmd_view_collection(collection)
    elif args.command == "export-csv":
        return cmd_export_csv(collection)
    elif args.command == "export-json":
        return cmd_export_json(collection)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
