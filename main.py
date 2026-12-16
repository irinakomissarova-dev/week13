import sqlite3

def show_menu():
    print("1. Show all games")
    print("2. Search games by title")
    print("3. Show games sorted by rating")
    print("0. Exit")

def get_games():
    connection = sqlite3.connect("games.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM games")

    games = cursor.fetchall()
    connection.close()

    for game in games:
        print(f"{game[1], game[2], game[5]}")


def search_games():
    title = input("Enter the title:")

    connection = sqlite3.connect("games.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM games WHERE title LIKE ?", (f"%{title}%",))

    games = cursor.fetchall()
    connection.close()

    if not games:
        print("No games found.")

    for game in games:
        print(f"{game[1], game[2], game[5]}")


def show_games_by_rating():
    connection = sqlite3.connect("games.db")
    cursor = connection.cursor()

    cursor.execute("SELECT title, release_year, rating FROM games ORDER BY rating DESC")

    games = cursor.fetchall()
    connection.close()

    for game in games:
        print(f"{game[0], game[1], game[2]}")


def main():
    while True:
        show_menu()
        choice = input("Choose an option:")

        match choice:
            case "1":
                print("Showing all the games...")
                get_games()
            case "2":
                print("Searching for the game...")
                search_games()
            case "3":
                print("Showing games sorted by rating...")
                show_games_by_rating()
            case "0":
                print("Goodbye!")
                break
            case _:
                print("Invalid option.")

main()
