import sqlite3

def get_all_games():
    
    with sqlite3.connect("db/TopGamesDB (1).db") as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, name, releaseYear
            FROM Game
            ORDER BY releaseYear 
        """)

        return cursor.fetchall()

def get_games_with_genres():
    
    with sqlite3.connect("db/TopGamesDB (1).db") as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT Game.name, Genre.name
            FROM Game
            JOIN GenreInGame ON Game.id = GenreInGame.gameId
            JOIN Genre ON Genre.id = GenreInGame.genreId
            ORDER BY Game.name, Genre.name;
        """)

        return cursor.fetchall()


def searh_game(keyword):

    with sqlite3.connect("db/TopGamesDB (1).db") as connection:
        cursor = connection.cursor()

        keyword_lower = keyword.lower()
        cursor.execute("""
            SELECT id, name, releaseYear
            FROM Game
            WHERE LOWER(name) LIKE ?
            ORDER BY name;
        """, (f"%{keyword_lower}%",))

    return cursor.fetchall()

games = searh_game("zel")

for game in games:
    print(game)