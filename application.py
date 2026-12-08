from pymongo import MongoClient
from bson.objectid import ObjectId

client = MongoClient("mongodb://localhost:27017/")

db = client["database"]


# DEVELOPERS
def add_developer():
    name = input("Developer name: ")
    country = input("Country: ")
    founded_year = int(input("Founded year: "))


    developer = {
        "name": name,
        "country": country,
        "founded_year": founded_year
    }

    db.developers.insert_one(developer)


def list_developers():
    developers = db.developers.find()

    for developer in developers:
        print(developer)

def update_developer():
    developer_id = input("Developer ID: ")
    name = input("New name: ")
    country = input("New country: ")
    founded_year = int(input("New founded year: "))

    db.developers.update_one(
        {"_id": ObjectId(developer_id)},
        {"$set": {
            "name": name,
            "country": country,
            "founded_year": founded_year
        }}
    )

def delete_developer():
    developer_id = input("Developer ID: ")

    db.developers.delete_one(
        {"_id": ObjectId(developer_id)}
    )

    print("Developer has been deleted!")



# GAMES

def add_game():
    title = input("Title: ")
    year = input("Year: ")
    genres = input("Genres (comma separated): ")
    multiplayer = input("Is multiplayer: ")
    price = input("Price: ")
    developer_id = input("Developer ID: ")

    game = {
        "title": title,
        "year": int(year),
        "genres": genres.split(","),
        "multiplayer": multiplayer == "yes",
        "price": float(price),
        "developer_id": ObjectId(developer_id)
    }

    db.games.insert_one(game)

    print(f"Game {title} has been added!")

def list_games():
    games = db.games.find()

    for game in games:
        print(game)

def update_game():
    game_id = input("Game ID: ")
    title = input("New title: ")
    year = input("New year: ")
    genres = input("New genres (comma separated): ")
    multiplayer = input("Is multiplayer: ")
    price = input("New price: ")
    developer_id = input("Developer ID: ")

    db.games.update_one(
        {"_id": ObjectId(game_id)},
        {"$set": {
            "title": title,
            "year": int(year),
            "genres": genres.split(","),
            "multiplayer": multiplayer == "yes",
            "price": float(price),
            "developer_id": ObjectId(developer_id)
        } }
 )
    print(f"Game {title} has been updated!")

def delete_game():
    game_id = input("Game ID: ")

    db.games.delete_one(
        {"_id": ObjectId(game_id)}
    )

    print("Game has been deleted!")

# DATABASE APPLICATION

print("Welcome to the game database application!")

def print_commands():
    print("Commands:")
    print("\t1) List developers")
    print("\t2) Add a developer")
    print("\t3) Edit a developer")
    print("\t4) Delete a developer")
    print("\t5) List games")
    print("\t6) Add a game")
    print("\t7) Edit a game")
    print("\t8) Delete a game")
    print("\t9) Exit application")

print_commands()

while True:
    command = input("Type in the command number: ")

    if command == "1":
        list_developers()
    elif command == "2":
        add_developer()
    elif command == "3":
        update_developer()
    elif command == "4":
        delete_developer()
    elif command == "5":
        list_games()
    elif command == "6":
        add_game()
    elif command == "7":
        update_game()
    elif command == "8":
        delete_game()
    elif command == "9":
        break
    else:
        print("I dont know that command")

print("Goodbye!")