from models.player import Player, trouver_joueur_par_id
from views.player_view import ask_player_info, show_player_added
from views.error_view import show_error


def add_player(players):
    last_name, first_name, birth_date, chess_id = ask_player_info()

    if trouver_joueur_par_id(players, chess_id) is not None:
        show_error("Un joueur a déjà cet identifiant.")
    else:
        player = Player(last_name, first_name, birth_date, chess_id)
        players.append(player)
        show_player_added(player)
