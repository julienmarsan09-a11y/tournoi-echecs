from views.error_view import show_error


def ask_tournament_info():
    print("\n--- Création d'un tournoi ---")
    name = input("Nom du tournoi : ")
    location = input("Lieu : ")
    start_date = input("Date de début (JJ/MM/AAAA) : ")
    end_date = input("Date de fin (JJ/MM/AAAA) : ")
    number_of_rounds = ask_number_of_rounds()
    description = input("Description (remarques du directeur) : ")

    return name, location, start_date, end_date, number_of_rounds, description


def ask_number_of_rounds():
    while True:
        answer = input("Nombre de tours (Entrée pour 4) : ")
        if answer == "":
            return 4
        elif answer.isdigit() and int(answer) > 0:
            return int(answer)
        else:
            show_error("Tapez un nombre supérieur à 0.")


def show_tournament_created(tournament):
    print(f"\nTournoi créé : {tournament}")


def ask_chess_id_to_add():
    chess_id = input("Identifiant du joueur a ajouter (ou 'fin' pour arreter) :")
    return chess_id


def show_player_added_to_tournament(player):
    print(f"\n{player} a ete ajoute au tournoi")
