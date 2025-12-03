import random
def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card
def score_cal(cards):
    hand = cards[:]
    score = sum(hand)
    while score > 21 and 11 in hand:
        hand[hand.index(11)] = 1
        score = sum(hand)
    return score

user_cards = [deal_card(),deal_card()]
computer_cards = [deal_card(),deal_card()]
print(f"your cards is{user_cards}")
print(f"computer cards is  {computer_cards}")
if score_cal(user_cards) == 21 and score_cal(computer_cards) == 21:
    print("its a draw")
elif score_cal(user_cards) < 21 and score_cal(computer_cards) == 21:
    print("you lost")
elif score_cal(user_cards) == 21 and score_cal(computer_cards) < 21:
    print("you win")


game_over = True
while game_over:
    if score_cal(user_cards) < 21:
        extra_card = input("do you want to draw or stand ?:")
        if extra_card == "draw":
            user_cards.append(deal_card())
            print(f"your cards now are {user_cards} and your card score is {score_cal(user_cards)}")
        elif extra_card ==  "stand":
            game_over = False
    elif score_cal(user_cards) > 21:
        print("you lost")
        game_over = False

game = True
while game:
    if score_cal(computer_cards) < 16:
        computer_cards.append(deal_card())
    elif score_cal(computer_cards) > 16:
        game = False

if score_cal(computer_cards) > score_cal(user_cards) and score_cal(computer_cards)<21:
    print("you lost")
    print(f"computer score is {score_cal(computer_cards)}")
elif score_cal(computer_cards) < score_cal(user_cards) and score_cal(user_cards)<21:
    print("you win")
    print(f"computer score is {score_cal(computer_cards)}")