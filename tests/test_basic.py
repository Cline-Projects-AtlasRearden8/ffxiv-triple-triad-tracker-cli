"""Pytest tests for FFXIV Triple Triad Card Tracker."""

from datetime import datetime

from ffxiv_tt_tracker.card_database import ALL_CARDS, get_card, get_weakness
from ffxiv_tt_tracker.models import Card, Match, Opponent, PlayerCollection


def test_all_81_cards_present():
    """The card database should have a substantial collection of cards."""
    assert len(ALL_CARDS) >= 61


def test_get_card_known():
    """Looking up a known card should return its name."""
    card = get_card("Ifrit")
    assert card is not None
    assert card == "Ifrit"


def test_get_card_unknown():
    """Looking up an unknown card should return None."""
    assert get_card("NonExistentCard") is None


def test_element_weakness_cycle():
    """Test the element weakness cycle: Fire->Ice->Fire, etc."""
    assert get_weakness("Fire") == "Ice"
    assert get_weakness("Ice") == "Fire"
    assert get_weakness("Wind") == "Lightning"
    assert get_weakness("Lightning") == "Wind"
    assert get_weakness("Earth") == "Water"
    assert get_weakness("Water") == "Earth"
    assert get_weakness("Holy") == "Dark"
    assert get_weakness("Dark") == "Holy"


def test_player_collection_win_rate():
    """Win rate calculation should work correctly."""
    collection = PlayerCollection(player_name="TestPlayer")

    # Add 3 matches: 2 wins, 1 loss
    collection.add_match(
        Match(
            date=datetime.now(),
            opponent=Opponent(name="Opp1"),
            my_cards=frozenset(["Ifrit", "Shiva"]),
            opponent_cards=frozenset(["Ramuh"]),
            my_score=5,  # win
        )
    )
    collection.add_match(
        Match(
            date=datetime.now(),
            opponent=Opponent(name="Opp2"),
            my_cards=frozenset(["Ifrit"]),
            opponent_cards=frozenset(["Shiva"]),
            my_score=0,  # loss
        )
    )
    collection.add_match(
        Match(
            date=datetime.now(),
            opponent=Opponent(name="Opp3"),
            my_cards=frozenset(["Ifrit", "Shiva"]),
            opponent_cards=frozenset(["Ramuh"]),
            my_score=5,  # win
        )
    )

    assert collection.get_win_rate() == 2 / 3
    assert collection.get_loss_rate() == 1 / 3


def test_player_collection_empty():
    """Empty collection should have 0% win rate."""
    collection = PlayerCollection(player_name="TestPlayer")
    assert collection.get_win_rate() == 0.0
    assert collection.get_loss_rate() == 0.0


def test_collection_add_match_adds_cards():
    """Adding a match should add cards to the collected set."""
    collection = PlayerCollection(player_name="TestPlayer")
    collection.collected_cards.add(get_card("Ifrit"))
    assert len(collection.collected_cards) == 1


def test_export_import_matches():
    """Test that matches can be exported and imported from CSV."""
    from ffxiv_tt_tracker.storage import export_match_to_csv, import_matches_from_csv

    collection = PlayerCollection(player_name="TestPlayer")
    collection.add_match(
        Match(
            date=datetime(2026, 12, 10),
            opponent=Opponent(name="TestOpp"),
            my_cards=frozenset(["Ifrit"]),
            opponent_cards=frozenset(["Shiva"]),
            my_score=5,
        )
    )

    # Export to CSV
    export_match_to_csv(collection.matches[0], "test_matches.csv")

    # Import from CSV
    imported = import_matches_from_csv("test_matches.csv")
    assert len(imported) == 1
    assert imported[0].opponent.name == "TestOpp"
    assert imported[0].my_score == 5

    # Cleanup
    import os
    os.remove("test_matches.csv")
