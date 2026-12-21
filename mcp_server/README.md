# Poker stats MCP server

A small [MCP](https://modelcontextprotocol.io) server that lets Claude read the stats your game saves in the `pokerstat` table. It is optional and separate from the game itself.

## What it offers Claude

| Tool | What it does |
|---|---|
| `get_player_stats(name)` | Hands played, hands won, wins and win rate for one player |
| `get_top_players(limit)` | Players with the most hands won (1 to 50), with win rate |

Both tools only read data. Nothing is changed or deleted.

## Setup

1. Install the packages (needs Python 3.11 or newer, and version 2 of the MCP SDK):

   ```
   pip install -r requirements.txt
   ```

2. Make sure MySQL is running and `dbpoker.sql` has been run, as described in the main README.
3. Create a MySQL user that can only read the table (recommended):

   ```sql
   CREATE USER 'poker_reader'@'localhost' IDENTIFIED BY 'choose-a-password';
   GRANT SELECT ON poker.pokerstat TO 'poker_reader'@'localhost';
   ```

4. Set the database login as environment variables (never put passwords in the code):

   ```
   export POKER_DB_USER=poker_reader
   export POKER_DB_PASSWORD=choose-a-password
   ```

   Optionally set `POKER_DB_HOST` if MySQL is not on the same computer (default is `localhost`).

## Try it

Open the SDK's test window and call a tool by hand:

```
mcp dev poker_mcp.py
```

## Connect it to Claude

The server runs on your own computer, so it works from Claude Desktop or Claude Code on that computer. Use `python` as the command and the full path to `poker_mcp.py` as the argument, with the two environment variables above. See the [Claude connectors documentation](https://claude.com/docs/connectors/building/mcp.md) for the exact steps for your app.

Then ask Claude things like "who has the best win rate?" or "show my stats for player Leo".

## Safety notes

- Keep the read-only MySQL user, so the tools cannot change your data.
- Only add tools you actually need.
- Do not commit passwords or `.env` files.
