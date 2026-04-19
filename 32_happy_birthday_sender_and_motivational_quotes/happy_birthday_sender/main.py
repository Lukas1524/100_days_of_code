import datetime as dt
from pandas import *
import smtplib
import random
SENDER= "sender@example.com"
PASSWORD = "app_password_here"
RECEIVER = "recipient@example.com"

birthday_csv = read_csv('birthdays.csv')
name_list = birthday_csv['name']
month_list = birthday_csv['month']
day_list = birthday_csv['day']
# 2. Check if today matches a birthday in the birthdays.csv
current_time = dt.datetime.now()
current_month = current_time.month
current_day = current_time.day
letters = ['letter_1.txt','letter_2.txt','letter_3.txt']
random_letter = random.choice(letters)
def send_email(correct_letter):
    try:
        with smtplib.SMTP('smtp.gmail.com',587) as connection:
            connection.starttls()
            connection.login(user = SENDER,password = PASSWORD)
            connection.sendmail(from_addr=SENDER,to_addrs=RECEIVER,msg = f'Subject:Happy Birthday\n\n{correct_letter}')
    except Exception as e:
        print(f'There was an error {e},please try again later!')

index = 0
someone_has_birthday = False
list_of_peoples_birthday = []
for day in day_list:
    if day == current_day and month_list[index] == current_month:
        someone_has_birthday = True
        correct_letter = random_letter.replace('[NAME]', name_list[index])
        list_of_peoples_birthday.append(name_list[index])
        with open(f'letter_templates/{random_letter}','r') as letter:
            letter = letter.read()
            correct_letter = letter.replace('[NAME]',name_list[index])
        send_email(correct_letter)
    index += 1

if someone_has_birthday is False:
    print('Nobody has birthday today')
else:
    someone_has_birthday = False
    if len(list_of_peoples_birthday) == 1:
        print(f'Today {''.join(list_of_peoples_birthday)} had birthday')
    else:
        print(f'Today {list_of_peoples_birthday} had birthday')
    list_of_peoples_birthday.clear()






