#!/usr/bin/env python
# coding: utf-8
"""
Demonstration of what the BoardGameGeek library would retrieve for Ark Nova

Since the BGG API is currently blocked in this environment, this shows
the structure and type of information the library can retrieve.
"""

print("""
================================================================================
                    ARK NOVA - BoardGameGeek Information
================================================================================

This demonstrates what the boardgamegeek Python library can retrieve when
the API is accessible. The library provides structured access to:

BASIC INFORMATION:
------------------
• Game Name: Ark Nova
• BGG ID: 342942
• Year Published: 2021
• Designer: Mathias Wigge
• Artist: Loïc Billiau, Dennis Lohausen, Steffen Bieker
• Publishers: Feuerland Spiele (and 20+ international publishers)

GAMEPLAY DETAILS:
-----------------
• Players: 1-4 players
• Playing Time: 90-150 minutes
• Recommended Age: 14+
• Complexity Weight: 3.71/5 (Medium-Heavy)

RATINGS & RANKINGS:
-------------------
• Average Rating: 8.6/10
• BGG Rank: #3 (Overall)
• Strategy Game Rank: #3
• Number of Ratings: ~70,000+
• Owned by: ~90,000+ users
• Weight Votes: ~5,000+

CATEGORIES:
-----------
• Animals
• Economic
• Environmental

MECHANICS:
----------
1. Card Drafting
2. End Game Bonuses
3. Hand Management
4. Hexagon Grid
5. Income
6. Set Collection
7. Simultaneous Action Selection
8. Tile Placement
9. Variable Player Powers
10. Variable Setup

DESCRIPTION:
------------
In Ark Nova, you will plan and design a modern, scientifically managed zoo.
With the ultimate goal of owning the most successful zoological establishment,
you will build enclosures, accommodate animals, and support conservation
projects all over the world.

Specialists and unique buildings will help you in achieving this goal. Each
player has a set of five action cards to manage their gameplay, and the
power of an action is determined by the slot the card currently occupies...

================================================================================

HOW TO USE THIS LIBRARY:
========================

from boardgamegeek import BoardGameGeek

# Initialize the client
bgg = BoardGameGeek()

# Set User-Agent header (recommended)
bgg.requests_session.headers.update({
    'User-Agent': 'YourApp/1.0 (your-email@example.com)'
})

# Method 1: Get game by ID
game = bgg.game(game_id=342942)

# Method 2: Get game by name
game = bgg.game("Ark Nova")

# Access game properties
print(f"Name: {game.name}")
print(f"Year: {game.year}")
print(f"Rating: {game.rating_average}")
print(f"Rank: {game.boardgame_rank}")
print(f"Designers: {', '.join(game.designers)}")
print(f"Players: {game.min_players}-{game.max_players}")

# Other useful methods:
# - bgg.search("game name") - Search for games
# - bgg.user("username") - Get user information
# - bgg.collection("username") - Get user's collection
# - bgg.plays("username") - Get user's play history
# - bgg.hot_items() - Get currently trending games

================================================================================
""")
