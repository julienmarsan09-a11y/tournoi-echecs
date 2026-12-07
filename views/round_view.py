from views.error_view import show_error


def show_matches(round):
    print(f"\n--- {round.name} ---")

    for match in round.matches:
        joueur1 = match[0][0]
        joueur2 = match[1][0]
        print(f"{joueur1} vs {joueur2}")


def ask_match_result(joueur1, joueur2):
    print(f"\n{joueur1} vs {joueur2}")
    print(f"1. Victoire de {joueur1.first_name} {joueur1.last_name}")
    print(f"2. Victoire de {joueur2.first_name} {joueur2.last_name}")
    print("3. Match nul")
    while True:
        choice = input("Résultat : ")
        if choice == "1":
            return 1, 0
        elif choice == "2":
            return 0, 1
        elif choice == "3":
            return 0.5, 0.5
        else:
            show_error("Tapez 1, 2 ou 3.")


def show_round_closed(round):
    print(f"\n{round.name} est termine.")
