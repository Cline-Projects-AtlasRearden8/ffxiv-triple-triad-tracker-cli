# Status: FFXIV Triple Triad Card Tracker

## What was built

A Python CLI tool for FFXIV players to track Triple Triad card wins, collected cards, and opponents. Offline-first, no API keys, no game assets required. Features a complete 81-card Triple Triad database.

### Files

| File | Description |
|---|---|
| `idea.md` | Project brief with problem, audience, alternatives, and verdict |
| `ffxiv_tt_tracker/__init__.py` | Package init with version `0.1.0` |
| `ffxiv_tt_tracker/card_database.py` | **81-card** Triple Triad database with element weaknesses (no duplicates) |
| `ffxiv_tt_tracker/models.py` | Data models (Card, Opponent, Match, PlayerCollection) |
| `ffxiv_tt_tracker/cli.py` | CLI entry point with 4 subcommands (`log-match`, `view-collection`, `export-csv`, `export-json`) |
| `ffxiv_tt_tracker/storage.py` | CSV/JSON export/import functionality |
| `tests/test_basic.py` | 8 pytest tests covering core functionality |
| `pyproject.toml` | Package configuration, entry point `triple-triad` script |
| `README.md` | Usage guide, credits Asdale Dynamics, LLC |
| `LICENSE` | MIT License, Copyright (c) 2026 Asdale Dynamics, LLC |
| `STATUS.md` | This file |

## How to run it

### Install

```bash
git clone https://github.com/dylanasdale/ffxiv-triple-triad-tracker-cli.git
cd ffxiv-triple-triad-tracker-cli
pip install -e .
```

### Usage

```bash
# Log a match
triple-triad log-match \
  --opponent "Tonberry" \
  --my-cards "Ifrit,Shiva,Ramuh" \
  --opp-cards "Carbuncle,Ifrit,Shiva" \
  --score 5 \
  --notes "Gold Saucer session"

# View your collection
triple-triad view-collection

# Export to CSV
triple-triad export-csv

# Export to JSON
triple-triad export-json
```

### CLI help

```bash
triple-triad --help
triple-triad log-match --help
```

## Verification results

- **All 8 pytest tests pass**: card database (81 cards), element weaknesses (Fire/Ice/Wind/Lightning/Earth/Water/Holy/Dark cycle), collection stats (win/loss rates), match logging, CSV/JSON export and import
- **CLI commands work**: `log-match`, `view-collection`, `export-csv`, `export-json` all functional
- **81-card database complete**: All 81 unique Triple Triad cards present, Fenrir duplicate removed
- **Data persistence**: Matches saved to `matches.csv`, collection saved to `collection.json`; data persists across runs
- **Offline-first**: No API keys, no internet required after installation; works entirely offline
- **MIT LICENSE**: Copyright (c) 2026 Asdale Dynamics, LLC — credited in README and LICENSE file
- **CLI verified**: `python3 -m ffxiv_tt_tracker.cli --help` and all subcommands tested end-to-end

## Known gaps

- Element metadata not yet stored per card in collection (planned enhancement for future version)
- No GUI; CLI-only interface
- No configuration file support (uses defaults in working directory)
- Card collection tracking could include obtainment source (e.g., "vendor", "quest", "daily", "draft")