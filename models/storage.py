import json
from models.player import creer_joueur_depuis_dict
from models.tournament import creer_tournoi_depuis_dict


def save_players(players):
    liste_de_dicos = []
    for player in players:
        liste_de_dicos.append(player.to_dict())

    with open("joueurs.json", "w") as fichier:
        json.dump(liste_de_dicos, fichier)


def load_players():
    try:
        with open("joueurs.json", "r") as fichier:
            liste_de_dicos = json.load(fichier)
        players = []
        for dico in liste_de_dicos:
            players.append(creer_joueur_depuis_dict(dico))

        return players
    except FileNotFoundError:
        # Premier lancement : le fichier n'existe pas encore
        return []


def save_tournaments(tournaments):
    liste_de_dicos = []
    for tournament in tournaments:
        liste_de_dicos.append(tournament.to_dict())

    with open("tournois.json", "w") as fichier:
        json.dump(liste_de_dicos, fichier)


def load_tournaments(players):
    try:
        with open("tournois.json", "r") as fichier:
            liste_de_dicos = json.load(fichier)
        tournaments = []
        for dico in liste_de_dicos:
            tournaments.append(creer_tournoi_depuis_dict(dico, players))
        return tournaments
    except FileNotFoundError:
        return []
