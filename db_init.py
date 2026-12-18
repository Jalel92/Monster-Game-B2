import os
import pymongo


def perso(name, attack, defense, hp):
    return {"name": name, "attack": attack, "defense": defense, "hp": hp}


personnages = [
    perso("Dagger", 23, 6, 105),
    perso("Blake", 19, 9, 95),
    perso("Ranger", 17, 15, 120),
    perso("Ace", 25, 3, 70),
    perso("Duke", 14, 12, 110),
    perso("Phoenix", 22, 8, 85),
    perso("Cobra", 18, 7, 90),
    perso("Hawk", 20, 5, 80),
    perso("Field", 16, 13, 90),
    perso("Striker", 15, 10, 100),
]       


monstres = [
    perso("Nocthrax", 25, 15, 200),
    perso("Thirvaan", 18, 10, 100),
    perso("Bruthenkar", 22, 12, 150),
    perso("Malavreth", 28, 18, 180),
    perso("Sylvakra", 15, 7, 90),
    perso("Ombrecorce", 22, 14, 140),
    perso("Croc-de-Givre", 25, 12, 130),
    perso("Silex", 19, 20, 170),
    perso("Vesper", 27, 9, 105),
    perso("Écumeur", 21, 15, 155),
]

objets = [
    {"name": "Épée", "stat": "attack", "bonus": 5},
    {"name": "Bouclier", "stat": "defense", "bonus": 5},
    {"name": "Armure", "stat": "hp", "bonus": 20},
    {"name": "Pillules", "stat": "hp", "bonus": 30},
]


def init_db():
    # Même connexion et même base que la correction
    client = pymongo.MongoClient(os.getenv("MONGO_URL"))
    db = client["game_db"]

    # On vide puis on remplit (les scores sont conservés)
    db["characters"].drop()
    db["monsters"].drop()
    db["items"].drop()
    db["characters"].insert_many(personnages)
    db["monsters"].insert_many(monstres) 
    db["items"].insert_many(objets)

    print("Base de données initialisée.")
    client.close()


if __name__ == "__main__":
    init_db()