def ask_player_action() -> str:
    fleg = True
    while fleg:
        answer = input("Enter H to hit and S to stand:")
        if answer == "h" or answer == "H" or answer == "s" or answer == "S":
            fleg = False
    return answer.upper()