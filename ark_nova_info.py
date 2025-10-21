#!/usr/bin/env python
# coding: utf-8
"""
Script to fetch information about Ark Nova from BoardGameGeek
"""
from boardgamegeek import BoardGameGeek

# Create a BGG client (disable caching to avoid compatibility issues)
bgg = BoardGameGeek(cache=None)

# Add a User-Agent header to avoid 403 errors from the BoardGameGeek API
# The API requires identifying the client making requests
bgg.requests_session.headers.update({
    'User-Agent': 'Mozilla/5.0 (compatible; BoardGameGeekPythonLibrary/1.0; +https://github.com/lcosmin/boardgamegeek)'
})

# Ark Nova's BGG ID is 342942 (looked up from boardgamegeek.com)
# Let's fetch it directly by ID
print("Fetching Ark Nova (ID: 342942) from BoardGameGeek...")
print()

try:
    game = bgg.game(game_id=342942)

    if game:
        print("="*70)
        print(f"  {game.name}")
        print("="*70)
        print(f"Year Published: {game.year}")
        print(f"BGG ID: {game.id}")
        print(f"Designer(s): {', '.join(game.designers) if game.designers else 'N/A'}")
        print(f"Artist(s): {', '.join(game.artists) if game.artists else 'N/A'}")

        # Show first 5 publishers
        if game.publishers:
            pub_list = ', '.join(game.publishers[:5])
            if len(game.publishers) > 5:
                pub_list += f' (and {len(game.publishers) - 5} more...)'
            print(f"Publisher(s): {pub_list}")
        else:
            print("Publisher(s): N/A")

        print()
        print(f"Players: {game.min_players}-{game.max_players} players")
        print(f"Playing Time: {game.playing_time} minutes")
        print(f"Recommended Age: {game.min_age}+")

        print()
        print("--- RATINGS & RANKINGS ---")
        print(f"Average Rating: {game.rating_average:.2f}/10")
        print(f"BGG Rank: #{game.boardgame_rank}" if game.boardgame_rank else "BGG Rank: Not ranked")
        print(f"Number of Ratings: {game.users_rated:,}")
        print(f"Owned by: {game.users_owned:,} users")

        print()
        print("--- CATEGORIES ---")
        if game.categories:
            for cat in game.categories:
                print(f"  • {cat}")
        else:
            print("  None listed")

        print()
        print("--- MECHANICS ---")
        if game.mechanics:
            for i, mech in enumerate(game.mechanics[:10], 1):  # Show first 10
                print(f"  {i}. {mech}")
            if len(game.mechanics) > 10:
                print(f"  ... and {len(game.mechanics) - 10} more")
        else:
            print("  None listed")

        print()
        print("--- DESCRIPTION ---")
        if game.description:
            # Clean up description and show first 600 characters
            desc = game.description.replace('&rsquo;', "'").replace('&mdash;', '—')
            desc = desc.replace('&#10;', '\n')
            if len(desc) > 600:
                desc = desc[:600].rsplit(' ', 1)[0] + "..."
            print(desc)
        else:
            print("No description available")

        print()
        print("="*70)
        print(f"View on BGG: https://boardgamegeek.com/boardgame/{game.id}")
        print("="*70)
    else:
        print("❌ Could not retrieve game information!")

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
