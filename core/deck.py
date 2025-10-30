import random


def build_standard_deck() -> list[dict]:
    result = []
    type_suite = ["H", "S", "D", "C"]
    type_rank = ["A","2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    for i in range(4):
        for j in range(13):
            result.append({"rank":type_rank[j],"suite":type_suite[i]})
    return result

def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
    for x in range(swaps):
        i = random.randint(0,51)
        i_card_suite = deck[i]["suite"]
        flag = True
        while flag:
            j = random.randint(0,51)
            if j != i:
                if i_card_suite == "H" and j // 5 == 0:
                    flag =False
                elif i_card_suite == "C" and j // 3 == 0:
                    flag =False
                elif i_card_suite == "D" and j // 2 == 0:
                    flag =False
                elif i_card_suite == "S" and j // 7 == 0:
                    flag = False
        deck[i],deck[j] = deck[j],deck[i]
    return deck







