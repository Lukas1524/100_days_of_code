from art import logo
import random

def players_turn(user_numbers,sum_from_user_numbers,cards,new_card):
    while new_card == "yes":
        if sum_from_user_numbers == 21:
            print("Your sum is 21 so now it's the dealer's turn")
            return sum_from_user_numbers
        else:
            number_choice = random.choice(cards)
            if number_choice == 11:
                user_numbers.append(11)
                sum_from_user_numbers = sum(user_numbers)
                if sum_from_user_numbers > 21:
                    user_numbers.remove(11)
                    user_numbers.append(1)
                    sum_from_user_numbers = sum(user_numbers)
                    print(f"Your numbers are:{user_numbers} and your list is {sum_from_user_numbers}")
                else:
                    print(f"Your numbers are:{user_numbers} and your list is {sum_from_user_numbers}")
            elif number_choice != 11:
                user_numbers.append(number_choice)
                sum_from_user_numbers = sum(user_numbers)
                if sum_from_user_numbers <= 21:
                    print(f"Your numbers are:{user_numbers} and your list is {sum_from_user_numbers}")
                elif sum_from_user_numbers > 21:
                    if 11 in user_numbers:
                        user_numbers.remove(11)
                        user_numbers.append(1)
                        sum_from_user_numbers = sum(user_numbers)
                        print(f"Your numbers are:{user_numbers} and your list is {sum_from_user_numbers}")
                    else:
                        sum_from_user_numbers = sum(user_numbers)
                        print(f"You loose as your sum is {sum_from_user_numbers},so it's bigger than 21 --> you loose")
                        return sum_from_user_numbers
            new_card = input("would you like to get new card type 'yes' if you want to pass type 'no' ").lower()
    return sum_from_user_numbers

def dealers_turn_and_summarize(XXX,dealer_numbers,cards):
    dealer_numbers.remove("XXX")
    dealer_numbers.append(XXX)
    sum_from_dealer_numbers = sum(dealer_numbers)
    while sum_from_dealer_numbers < 17:
        number_choice = random.choice(cards)
        if number_choice == 11:
            dealer_numbers.append(11)
            sum_from_dealer_numbers = sum(dealer_numbers)
            if sum_from_dealer_numbers > 21:
                dealer_numbers.remove(11)
                dealer_numbers.append(1)
                sum_from_dealer_numbers = sum(dealer_numbers)
            else:
                continue
        elif number_choice != 11:
            dealer_numbers.append(number_choice)
            sum_from_dealer_numbers = sum(dealer_numbers)
            if sum_from_dealer_numbers > 21:
                if 11 in dealer_numbers:
                    dealer_numbers.remove(11)
                    dealer_numbers.append(1)
                    sum_from_dealer_numbers = sum(dealer_numbers)
                else:
                    return sum_from_dealer_numbers
            else:
                continue
    return sum_from_dealer_numbers

to_play = input("Do you want to play a game of Blackjack? Type 'yes' or 'no': ").lower()
while to_play == "yes":
    print(logo)
    user_numbers = []
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    for i in range(2):
        number_choice = random.choice(cards)
        if number_choice == 11:
            cards.remove(11)
        user_numbers.append(number_choice)
    cards.append(11)
    dealer_numbers = []
    sum_from_user_numbers = sum(user_numbers)
    for i in range(1):
        cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
        number_choice = random.choice(cards)
        XXX = random.choice(cards)
        dealer_numbers.append(number_choice)
        dealer_numbers.append("XXX")
    print(f"Your cards:{user_numbers},current score:{sum_from_user_numbers}")
    print(f"Dealer's first card: {dealer_numbers}")
    new_card = input("would you like to get new card type 'yes' if you want to pass type 'no' ").lower()
    final_sum_from_user = players_turn(user_numbers=user_numbers, sum_from_user_numbers=sum_from_user_numbers,
                                       cards=cards, new_card=new_card)
    if final_sum_from_user > 21:
        print("The dealer wins")
        to_play = input("Do you want to play a game of Blackjack? Type 'yes' or 'no': ").lower()
    else:
        final_sum_from_dealer = dealers_turn_and_summarize(XXX=XXX, dealer_numbers=dealer_numbers, cards=cards)
        if final_sum_from_dealer > 21:
            print(f"You win as the the dealer's sum was {final_sum_from_dealer}, so it is bigger than 21 --> You win")
        elif final_sum_from_dealer > final_sum_from_user:
            print(f"You loose because your sum was {final_sum_from_user},dealers sum was {final_sum_from_dealer}")
        elif final_sum_from_dealer == final_sum_from_user:
            print(f"It's a draw because you both had number {final_sum_from_dealer}")
        else:
            print(f"You win because your sum was {final_sum_from_user},dealers sum was {final_sum_from_dealer}")
        to_play = input("Do you want to play a game of Blackjack? Type 'yes' or 'no': ").lower()
print("Ok,we will end the game, bye bye")






















