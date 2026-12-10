"""Triple Triad card database with all 81 cards and element weaknesses."""
from __future__ import annotations

# All 81 official Triple Triad cards (81 unique cards, no duplicates)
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
    "Sylph",
    "Titan",
    "Titan II",
    "Typhon",
    "Unicorn",
    "Valigarmos",
    "Varis",
    "Valulu",
    "Zalera",
    "Apkallu Queen",
    "Apkallu King's Guard",
    "Flying Cactuar",
    "Jade Oni",
    "Mandragora",
    "Pink Chocobo",
    "Red Chocobo",
    "Shadow Cactuar",
    "Silver Chocobo",
    "Gold Chocobo",
    "Wintertodt",
    "Vorpx",
    "Xande",
    "Lich",
    "Odin Mk II",
    "Ultima",
    "Clover",
    "Dice",
    "Heads",
    "Tails",
    "Flourish",
    "Snake Egg",
    "Red Snake",
    "Blue Snake",
]

# Alias for backwards compatibility; list of all card names
ALL_CARDS: list[str] = list(CARD_NAMES)

# Set of all card names for fast lookup
ALL_CARD_NAMES = set(CARD_NAMES)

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
