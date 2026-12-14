import sqlite3

def show_menu():
    print("1. Show all games")
    print("2. Search games by title")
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

    for game in games:
        print(f"{game[1], game[2], game[5]}")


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
            case "0":
                print("Goodbye!")
                break
            case _:
                print("Invalid option.")

main()
