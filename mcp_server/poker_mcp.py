"""MCP server that lets Claude look up poker stats from the `pokerstat` table.

It only reads data. Run it with:  python poker_mcp.py
Set POKER_DB_USER and POKER_DB_PASSWORD first (optionally POKER_DB_HOST).
"""

import os

import mysql.connector
from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations

mcp = MCPServer("poker-stats")

# Both tools only read data, and they tell Claude so.
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False)


def _connect():
    """Open a database connection using environment variables (no passwords in code)."""
    return mysql.connector.connect(
        host=os.environ.get("POKER_DB_HOST", "localhost"),
        user=os.environ["POKER_DB_USER"],
        password=os.environ["POKER_DB_PASSWORD"],
        database="poker",
    )


def _with_win_rate(row):
    """Add a win_rate_percent field to a pokerstat row."""
    played = row.get("HANDSPLAY") or 0
    won = row.get("HANDSWON") or 0
    row["win_rate_percent"] = round(100 * won / played, 1) if played else 0.0
    return row


@mcp.tool(annotations=READ_ONLY)
def get_player_stats(name: str) -> dict:
    """Return hands played, hands won, wins and win rate for one player."""
    conn = _connect()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM pokerstat WHERE PNAME = %s", (name,))
        row = cur.fetchone()
    finally:
        conn.close()
    return _with_win_rate(row) if row else {"error": f"player '{name}' not found"}


@mcp.tool(annotations=READ_ONLY)
def get_top_players(limit: int = 5) -> list[dict]:
    """Return the players with the most hands won, with their win rate (limit 1 to 50)."""
    limit = max(1, min(int(limit), 50))
    conn = _connect()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM pokerstat ORDER BY HANDSWON DESC LIMIT %s", (limit,))
        rows = cur.fetchall()
    finally:
        conn.close()
    return [_with_win_rate(r) for r in rows]


if __name__ == "__main__":
    mcp.run()
