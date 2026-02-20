import pandas
csv_file = pandas.read_csv('nato_phonetic_alphabet.csv')
nato_alphabet = {row.letter:row.code for index,row in csv_file.iterrows()}
user_input = input('Enter the word: ').upper()
final_list = [nato_alphabet[letter] for letter in user_input]
print(final_list)

