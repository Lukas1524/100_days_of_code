import random
import datetime as dt
import smtplib

SENDER= "sender@example.com"
PASSWORD = "app_password_here"
RECEIVER = "recipient@example.com"

with open('quotes.txt') as motivational_file:
    quotes = motivational_file.readlines()
quote = random.choice(quotes)
current_time = dt.datetime.now()
day_of_the_week = current_time.weekday()
if day_of_the_week == 0:
    connection = smtplib.SMTP('smtp.gmail.com',587)
    connection.starttls()
    connection.login(user = SENDER,password = PASSWORD)
    connection.sendmail(from_addr=SENDER,to_addrs=RECEIVER,msg = f'Subject:Monday Motivational quote\n\n{quote}')
    connection.close()



