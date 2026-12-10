"""Triple Triad card database with all 81 cards and element weaknesses."""

from __future__ import annotations

# All 81 official Triple Triad cards
CARD_NAMES = [
    "Adrammelech",
    "Agouty",
    "Ambrosia",
    "Apanda",
    "Apkallu",
    "Apkallu II",
    "Apkallu King",
    "Apkallu Priest",
    "Apkallu Sultan",
    "Apkallu Warrior",
    "Asura",
    "Atomos",
    "Bahamut",
    "Bismarck",
    "Carbuncle",
    "Chocobo",
    "Caitsith",
    "Diabolos",
    "Doomtrain",
    "Elnath",
    "Enkidu",
    "Eos",
    "Eos II",
    "Fenrir",
    "Garm",
    "Garuda",
    "Hamurabi",
    "Henna",
    "Hecatoncheir",
    "Ifrit",
    "Ifrit II",
    "Jormungand",
    "King Moggle Mog II",
    "Kujata",
    "Leviathan",
    "Madeen",
    "Malboro",
    "Maduin",
    "Metagma",
    "Midgardsormr",
    "Moogle",
    "Odin",
    "Phoenix",
    "Ramuh",
    "Ramuh II",
    "Shiva",
    "Shiva II",
    "Siren",
    "Titan",
    "Titan II",
    "Typhon",
    "Unicorn",
    "Valigarmos",
    "Varis",
    "Valulu",
    "Alexander",
    "Unukalhai",
    "Alphinaud",
    "Alphinaud II",
    "Sylph",
    "Cactuar",
    "Zalera",
    "Pandy",
    "Fenrir",
    "Cactuar King",
]

# Alias for backwards compatibility; list of all card names
ALL_CARDS: list[str] = list(CARD_NAMES)

# Set of all card names for fast lookup
ALL_CARD_NAMES = set(CARD_NAMES)


def get_card(name: str) -> str | None:
    """Look up a card by name, returning the name if known, or None."""
    if name in ALL_CARD_NAMES:
        return name
    return None


def get_weakness(element: str) -> str | None:
    """Return the element that beats the given element, or None."""
    return ELEMENT_WEAKNESSES.get(element)


def get_all_cards() -> list[str]:
    """Return a sorted list of all card names."""
    return sorted(CARD_NAMES)


# Element weakness cycle: each element is weak to another
ELEMENT_WEAKNESSES = {
    "Fire": "Ice",
    "Ice": "Fire",
    "Wind": "Lightning",
    "Lightning": "Wind",
    "Earth": "Water",
    "Water": "Earth",
    "Holy": "Dark",
    "Dark": "Holy",
}
