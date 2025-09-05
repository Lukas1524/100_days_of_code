name1 = input("Tell me the first name: ").lower()
name2 = input("Tell me the second name: ").lower()
def calculate_love_score(name1, name2):
    counter1 = 0
    counter2 = 0
    whole_name = name1 + name2
    love = ["l", "o", "v", "e"]
    true = ["t", "r", "u", "e"]
    for letter in whole_name:
        if letter in true:
            counter1 += 1
    for letter in whole_name:
        if letter in love:
            counter2 += 1
    counter1 = str(counter1)
    counter2 = str(counter2)
    final_counter = counter1 + counter2
    print(f"Your love percentage is: {final_counter}")


calculate_love_score(name1, name2)
