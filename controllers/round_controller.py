from views.round_view import show_matches, ask_match_result, show_round_closed
from views.error_view import show_error


def lancer_round(tournament):
    nombre_joueurs = len(tournament.players)

    if tournament.is_finished():
        show_error("Le tournoi est terminé.")
    elif nombre_joueurs < 2 or nombre_joueurs % 2 != 0:
        show_error("Il faut un nombre pair de joueurs (au moins 2).")
    elif len(tournament.rounds) > 0 and tournament.rounds[-1].end_datetime is None:
        show_error("Clôturez le round en cours avant d'en lancer un autre.")
    else:
        round = tournament.start_next_round()
        show_matches(round)


def saisir_resultats(round, sauvegarder):
    if round.end_datetime is not None:
        show_error("Ce round est déjà clôturé.")
        return

    for match in round.matches:
        joueur1 = match[0][0]
        joueur2 = match[1][0]
        score1, score2 = ask_match_result(joueur1, joueur2)
        round.record_result(match, score1, score2)
        sauvegarder()


def cloturer_round(round):
    if round.end_datetime is not None:
        show_error("Ce round est déjà clôturé.")
    elif not round.is_complete():
        show_error("Saisissez tous les résultats avant de clôturer.")
    else:
        round.close()
        show_round_closed(round)
