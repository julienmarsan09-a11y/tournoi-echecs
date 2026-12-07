from views.error_view import show_error


def show_menu():
    print("\n--- Menu principal ---")
    print("1. Ajouter un joueur")
    print("2. Créer un tournoi")
    print("3. Ajouter des joueurs au tournoi")
    print("4. Lancer le round suivant")
    print("5. Saisir les resultats du round en cours")
    print("6. Cloturer le round en cours")
    print("7. Rapports")
    print("8. Quitter")


def ask_player_info():
    print("\n--- Ajout d'un joueur ---")
    last_name = input("Nom de famille : ")
    first_name = input("Prénom : ")
    while True:
        birth_date = input("Date de naissance (JJ/MM/AAAA) : ")
        if len(birth_date) == 10 and birth_date[2] == "/" and birth_date[5] == "/":
            break
        else:
            show_error("Format invalide, veuillez reessayer.")
    while True:
        chess_id = input("Identifiant national d'échecs (ex: AB12345) : ").upper()
        # 2 lettres puis 5 chiffres
        if len(chess_id) == 7 and chess_id[:2].isalpha() and chess_id[2:].isdigit():
            break
        else:
            show_error("Il faut 2 lettres suivies de 5 chiffres.")

    return last_name, first_name, birth_date, chess_id


def show_player_added(player):
    print(f"\nJoueur ajouté : {player}")
