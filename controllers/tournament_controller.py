from models.tournament import Tournament
from models.player import trouver_joueur_par_id
from views.tournament_view import (
    ask_tournament_info,
    show_tournament_created,
    ask_chess_id_to_add,
    show_player_added_to_tournament,
)
from views.error_view import show_error


def create_tournament(tournaments):
    name, location, start_date, end_date, number_of_rounds, description = ask_tournament_info()
    tournament = Tournament(name, location, start_date, end_date, number_of_rounds, description)
    tournaments.append(tournament)
    show_tournament_created(tournament)


def add_players_to_tournament(tournament, players, sauvegarder):
    if len(tournament.rounds) > 0:
        show_error("Le tournoi a commencé, on ne peut plus ajouter de joueurs.")
        return

    while True:
        chess_id = ask_chess_id_to_add()
        if chess_id == "fin":
            break

        player = trouver_joueur_par_id(players, chess_id.upper())

        if player is None:
            show_error("Aucun joueur trouve avec cet identifiant.")
        elif player in tournament.players:
            show_error("Ce joueur est déjà inscrit.")
        else:
            tournament.add_player(player)
            sauvegarder()
            show_player_added_to_tournament(player)
