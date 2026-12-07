def get_last_name(player):
    return player.last_name


def show_players_report(players):
    print("\n--- Liste des joueurs ---")
    joueurs_tries = sorted(players, key=get_last_name)
    for player in joueurs_tries:
        print(player)


def show_tournaments_report(tournaments):
    print("\n--- Liste des tournois ---")
    for tournament in tournaments:
        print(tournament)


def ask_tournament_name():
    name = input("Nom du tournoi : ")
    return name


def show_tournament_details(tournament):
    print(f"\n--- {tournament.name} ---")
    print(f"Lieu : {tournament.location}")
    print(f"Date de debut : {tournament.start_date}")
    print(f"Date de fin : {tournament.end_date}")
    print(f"Tour actuel : {tournament.current_round}/{tournament.number_of_rounds}")
    print(f"Description : {tournament.description}")


def show_tournament_players_report(tournament):
    print(f"\n--- Joueurs de {tournament.name} ---")
    joueurs_tries = sorted(tournament.players, key=get_last_name)
    for player in joueurs_tries:
        print(f"{player} - {tournament.get_points(player)} pts")


def show_tournament_rounds_report(tournament):
    print(f"\n--- Tours et matchs de {tournament.name} ---")
    for round_ in tournament.rounds:
        print(f"\n{round_.name}")
        print(f"Début : {round_.start_datetime}")
        if round_.end_datetime is None:
            print("Fin : en cours")
        else:
            print(f"Fin : {round_.end_datetime}")

        for match in round_.matches:
            joueur1, score1 = match[0]
            joueur2, score2 = match[1]
            print(f"  {joueur1} {score1} - {score2} {joueur2}")


def show_reports_menu():
    print("\n--- Rapports ---")
    print("1. Liste des joueurs")
    print("2. Liste des tournois")
    print("3. Details d'un tournoi")
    print("4. Liste des joueurs d'un tournoi")
    print("5. Liste des tours et matchs d'un tournoi")
    print("6. Retour au menu principal")
