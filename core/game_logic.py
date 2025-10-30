from .player_io import ask_player_action
def calculate_hand_value(hand: list[dict]) -> int:
    x = ["A","2","3","4","5","6","7","8","9","10","J","Q","K"]
    result = 0
    for i in range(len(hand)):
        y = x.index(hand[i]["rank"])+1
        if y > 10:
            y = 10
        result += y
    return result

def deal_two_each(deck: list[dict], player: dict, dealer: dict) -> None:
    player["hand"].append(deck[0])
    player["hand"].append(deck[1])
    dealer["hand"].append(deck[2])
    dealer["hand"].append(deck[3])
    del deck[0:4]
    print(f"player hand  value is :{calculate_hand_value(player["hand"])} \n Consists of:{player["hand"]}")
    print(f"dealer hand  value is :{calculate_hand_value(dealer["hand"])} \n Consists of:{dealer["hand"]}")

def dealer_play(deck: list[dict], dealer: dict) -> bool:
    while calculate_hand_value(dealer["hand"]) > 17:
        dealer["hand"].append(deck[0])
        del deck[0]
    if calculate_hand_value(dealer["hand"]) > 21:
        return False
    else:
        return True


def run_full_game(deck: list[dict], player: dict, dealer: dict) -> None:
    deal_two_each(deck,player,dealer)
    while calculate_hand_value(player["hand"]) < 21  :
        if ask_player_action() == "H":
            player["hand"].append(deck[0])
            del deck[0]
        else:
            if calculate_hand_value(player["hand"]) > 21:
                print("נפסלת")
                return
            else:
                if dealer_play(deck,dealer):
                    if calculate_hand_value(player["hand"]) > calculate_hand_value(dealer["hand"]):
                        print("ניצחת ")
                        return
                    else:
                        print("נפסלת")
                        return
                else:
                    print("ניצחת")
                    return
