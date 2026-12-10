Problem: FFXIV players tracking Triple Triad card collection on paper often end up with messy notebooks where they can't tell if they've already obtained a card, who they played against, or their win/loss record. Example: After a 45-minute Triple Triad session at the Gold Saucer, a player realizes they've forgotten whether they obtained the Queen of Hearts from Carteneau Duke, who they played to get it, or if they already have it in their collection, forcing them to replay matches they'd rather skip.

Who: FFXIV Triple Triad completionists and competitive players on servers like Balmung and Mateus who actively collect all 81 cards and track opponent matchups, but prefer keeping records offline for privacy or reliability during raids/downtime.

Today: They cope with handwritten logs, scattered paper notes, or memory-only tracking. This hurts because: (1) paper can be lost, damaged, or become illegible over time, (2) no quick way to search what cards they possess, (3) cannot calculate win rates against specific opponents or npcs, (4) difficult to share collection progress with Free Company members, (5) easy to accidentally log the same match twice or miss tracking entirely.

Alternatives: 
1. Third-party FFXIV card tracking websites - require account creation, internet connection, and often data-mined API keys; raise privacy concerns and don't work offline.
2. Generic spreadsheet templates (Google Sheets/Excel) - workable but not card-focused, overkill for simple tracking, hard to maintain offline, and require subscriptions or accounts for cloud features.

Why this wins: A dedicated offline-first CLI designed specifically for FFXIV Triple Triad card tracking. No API keys, no account required, works entirely offline. Commands like `triple-triad log-match`, `triple-triad view-collection`, and `triple-triad export-json` make logging fast. CSV/JSON export lets players analyze data in their favorite tools. Built for the 81-card Triple Triad format with element weaknesses. Zero dependencies beyond Python standard library.

VERDICT: BUILD