import art
import random
import game_data
print(art.logo)
game_over = False
points = 0
list_of_followers = []
first_random_number = random.randint(0,49)
print(f"Compare A: {game_data.data[first_random_number]['name']},{game_data.data[first_random_number]['description']},{game_data.data[first_random_number]['country']}")
list_of_followers.append(game_data.data[first_random_number]['follower_count'])
print(art.vs)
second_random_number = random.randint(0, 49)
print(f"Compare B: {game_data.data[second_random_number]['name']},{game_data.data[second_random_number]['description']},{game_data.data[second_random_number]['country']}")
list_of_followers.append(game_data.data[second_random_number]['follower_count'])
correct_answers = True
while correct_answers == True:
    guess = input("guess sho has more followers type 'A' or 'B' ")
    print('\n' * 10)
    if guess == 'A':
        if list_of_followers[0] > list_of_followers[1]:
            points += 1
            print(f'You have {points} points')
            print(f"Compare A: {game_data.data[first_random_number]['name']},{game_data.data[first_random_number]['description']},{game_data.data[first_random_number]['country']}")
            print(art.vs)
            second_random_number = random.randint(0, 49)
            while second_random_number == first_random_number:
                second_random_number = random.randint(0, 49)
            print(f"Compare B: {game_data.data[second_random_number]['name']},{game_data.data[second_random_number]['description']},{game_data.data[second_random_number]['country']}")
            del list_of_followers [1]
            list_of_followers.append(game_data.data[second_random_number]['follower_count'])
        elif list_of_followers[1] == list_of_followers[0]:
            points += 1
            print(f"It's a draw between them,you have {points} points")
            print(f"Compare A: {game_data.data[first_random_number]['name']},{game_data.data[first_random_number]['description']},{game_data.data[first_random_number]['country']}")
            print(art.vs)
            second_random_number = random.randint(0, 49)
            while second_random_number == first_random_number:
                second_random_number = random.randint(0, 49)
            print(f"Compare B: {game_data.data[second_random_number]['name']},{game_data.data[second_random_number]['description']},{game_data.data[second_random_number]['country']}")
            del list_of_followers[1]
            list_of_followers.append(game_data.data[second_random_number]['follower_count'])
        else:
            print(f'You have lost with {points} points')
            correct_answers = False
    if guess == 'B':
        if list_of_followers[1] > list_of_followers[0]:
            points += 1
            print(f'You have {points} points')
            first_random_number = random.randint(0, 49)
            while first_random_number == second_random_number:
                first_random_number = random.randint(0, 49)
            print(f"Compare A: {game_data.data[first_random_number]['name']},{game_data.data[first_random_number]['description']},{game_data.data[first_random_number]['country']}")
            print(art.vs)
            print(f"Compare B: {game_data.data[second_random_number]['name']},{game_data.data[second_random_number]['description']},{game_data.data[second_random_number]['country']}")
            del list_of_followers[0]
            list_of_followers.insert(0,game_data.data[first_random_number]['follower_count'])
        elif list_of_followers[1] == list_of_followers[0]:
            print(f"It's a draw between them,you have {points} points")
            first_random_number = random.randint(0,49)
            while first_random_number == second_random_number:
                first_random_number = random.randint(0, 49)
            print(f"Compare A: {game_data.data[first_random_number]['name']},{game_data.data[first_random_number]['description']},{game_data.data[first_random_number]['country']}")
            print(art.vs)
            print(f"Compare B: {game_data.data[second_random_number]['name']},{game_data.data[second_random_number]['description']},{game_data.data[second_random_number]['country']}")
            del list_of_followers[0]
            list_of_followers.append(game_data.data[first_random_number]['follower_count'])
        else:
            print(f'You have lost with {points} points')
            correct_answers = False
























