import sqlite3

def get_games_by_publisher(game_publisher):
    
    with sqlite3.connect("db/TopGamesDB (1).db") as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT Game.name, Publisher.name
            FROM Game
            JOIN GamePublisher ON Game.id = GamePublisher.gameId
            JOIN Publisher ON Publisher.id = GamePublisher.publisherId
            WHERE LOWER(Publisher.name) = LOWER(?)
            ORDER BY Game.name;
        """, (game_publisher,))

        return cursor.fetchall()
    
games = get_games_by_publisher("nintendo")

for game in games:
    print(f"{game[0]} is published by {game[1]}")


