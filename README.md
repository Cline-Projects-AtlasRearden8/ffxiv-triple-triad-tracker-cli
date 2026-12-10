# FFXIV Triple Triad Card Tracker

Offline-first CLI for FFXIV players to log Triple Triad matches, track collected cards, and export data to CSV/JSON.

## About

This tool helps FFXIV Triple Triad players track their card collection and match history without needing API keys, internet connectivity, or third-party websites. Data is stored locally in JSON/CSV format.

**Built by Asdale Dynamics, LLC for the FFXIV community.**

## Features

- **Log matches**: Record opponent, your cards, opponent's cards, and match outcome (score 0-5, where 5 = win, 0 = loss, 1-4 = partial/aborted)
- **View collection**: See all 81 cards collected, with element weaknesses and match statistics
- **Match statistics**: Win/loss rates from your match history, plus total matches played
- **Offline-first**: No API keys, no account required, works entirely offline or offline-after-install
- **CSV/JSON export**: Export collection and match data to analyze in spreadsheets or other tools
- **81-card database**: Complete Triple Triad card database with element weaknesses and interaction cycle
- **Data persistence**: Matches and collections saved locally as JSON/CSV files in your working directory

## Installation

```bash
# Clone or download the repository
git clone https://github.com/dylanasdale/ffxiv-triple-triad-tracker-cli.git
cd ffxiv-triple-triad-tracker-cli

# Install dependencies
pip install -e .
```

## Usage

### Log a match

```bash
triple-triad log-match \
  --opponent "Tonberry" \
  --server "Balmung" \
  --my-cards "Ifrit,Shiva,Ramuh" \
  --opp-cards "Carbuncle,Ifrit,Shiva" \
  --score 5 \
  --notes "Gold Saucer session"
```

### View your collection

```bash
triple-triad view-collection
```

### Export data

```bash
triple-triad export-csv
triple-triad export-json
```

### See help

```bash
triple-triad --help
triple-triad log-match --help
```

## Configuration

No configuration needed. The tool stores data in `collection.json` and `matches.csv` in the current working directory by default. Data is persistent across runs.

## License

```text
MIT License

Copyright (c) 2026 Asdale Dynamics, LLC

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
Software.
```
