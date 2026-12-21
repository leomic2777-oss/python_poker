# Python Poker

A two-player Texas Hold'em game built with Python and Pygame. You play heads-up against a bot, choosing between the Vegas and Tokyo tables.

## Requirements

- Python 3.9 or newer
- [Pygame](https://www.pygame.org/)
- `mysql-connector-python`
- MySQL server (used for saving player stats)

Install the Python packages:

```
pip install pygame mysql-connector-python
```

## Database setup

1. Make sure MySQL is running locally.
2. Run the script `dbpoker.sql` to create the `poker` database and the `pokerstat` table.
3. Check the connection settings in `connector.py` (host, user, password) match your MySQL setup.

## Run the game

Run it from inside the project folder, because the images and sounds load from the current directory:

```
python gui.py
```

## Project files

| File | Purpose |
|---|---|
| `gui.py` | Game window and main loop (start here) |
| `menu.py` | Home screen and settings |
| `level_select.py` | Table selection (Vegas / Tokyo) |
| `game.py` | Betting rounds and game rules |
| `handeval.py` | Poker hand ranking |
| `dealing.py` | Card loading and dealing animation |
| `chips.py`, `button.py` | Chip and button drawing helpers |
| `connector.py` | MySQL stats connection |
| `dbpoker.sql` | Database setup script |
| `Cards/` | Card images |
