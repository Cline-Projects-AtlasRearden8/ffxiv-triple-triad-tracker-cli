"""Data models for Triple Triad tracking."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class Card:
    """A Triple Triad card, represented by name and element."""

    name: str
    element: str | None = None
    obtained_via: str | None = None  # e.g., "vendor", "quest", "daily", "draft"


@dataclass
class Opponent:
    """An opponent player or NPC."""

    name: str
    server: str | None = None
    notes: str = ""


@dataclass
class Match:
    """A Triple Triad match played."""

    date: datetime
    opponent: Opponent
    my_cards: frozenset[Card]
    opponent_cards: frozenset[Card]
    my_score: int  # 0-5, 5 = won, 0 = lost, 1-4 = partial/aborted
    notes: str = ""


@dataclass
class PlayerCollection:
    """A player's collected cards and match history."""

    player_name: str
    collected_cards: set[Card] = field(default_factory=set)
    matches: list[Match] = field(default_factory=list)

    def add_match(self, match: Match) -> None:
        self.matches.append(match)
        for card in match.my_cards:
            self.collected_cards.add(card)

    def get_win_rate(self) -> float:
        if not self.matches:
            return 0.0
        wins = sum(1 for m in self.matches if m.my_score == 5)
        return wins / len(self.matches)

    def get_loss_rate(self) -> float:
        if not self.matches:
            return 0.0
        losses = sum(1 for m in self.matches if m.my_score == 0)
        return losses / len(self.matches)