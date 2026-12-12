import sqlite3
from pathlib import Path

database = Path(__file__).with_name("games.db")


def show_menu():
    print("1. Show all games")
    print("2. Search games by title")
    print("3. Show games sorted by rating")
    print("0. Exit")


def show_all_games():
    connection = sqlite3.connect(database)
    games = connection.execute("SELECT title, release_year, platform FROM games").fetchall()
    connection.close()
    for game in games:
        print(*game, sep=" | ")


def search_games():
    title = input("Enter the title: ")
    connection = sqlite3.connect(database)
    games = connection.execute(
        "SELECT title, release_year, platform FROM games WHERE title LIKE ?",
        (f"%{title}%",)
    ).fetchall()
    connection.close()
    if not games:
        print("No games found.")
    for game in games:
        print(*game, sep=" | ")


def show_games_by_rating():
    connection = sqlite3.connect(database)
    games = connection.execute(
        "SELECT title, release_year, rating FROM games ORDER BY rating DESC"
    ).fetchall()
    connection.close()
    for game in games:
        print(*game, sep=" | ")


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")
        match choice:
            case "1":
                show_all_games()
            case "2":
                search_games()
            case "3":
                show_games_by_rating()
            case "0":
                print("Goodbye!")
                break
            case _:
                print("Invalid option.")


if __name__ == "__main__":
    main()
