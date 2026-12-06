from flask import Flask
from random import randint

app = Flask(__name__)

random_num = randint(1,10)


def h1_structure(func):
    def wrapper():
        result = func()
        return f"<h1>{result}</h1>"\
            '<img src="https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif">'
    return wrapper

def h1_structure_with_img_and_colours(func):
    def wrapper_function(num):
        result = func(num)
        return f"<h1 style='color:{result[2]}'>{result[0]}</h1>" \
               f"<img src='{result[1]}'>"
    return wrapper_function



@app.route("/")
@h1_structure
def display_text():
    return f"Guess a number between 1 and 10"

@app.route("/<int:num>")
@h1_structure_with_img_and_colours
def check_number(num):
    if num == random_num:
        return "You found the number",'https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExaHpzZ3BwZzN6OG9iaTQ4aG9wcGp0MGg2aGgzd3dsZXp2czhtMWN4cSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/8pYMOn1sEb43EloTf8/giphy.webp',"purple"
    elif 1 <= num <= 10:
        if num > random_num:
            return "Too big,try again!",'https://media3.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3cTUydGRhMWNrcnhrOTRzeTl2N28zZmM5OWN2dGtlNTZkc2N0MWRscCZlcD12MV9naWZzX3NlYXJjaCZjdD1n/UFRtykmfyBA8F7qPh9/200.webp',"blue"
        else:
            return "Too small,try again!",'https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExdmhidWU2dm95Y2ZrankyZ3drZm8yc25mYW54cm8wd2Fia3FveGlhaiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/IevhwxTcTgNlaaim73/200.webp',"green"
    else:
        return "The number that you entered is out of the range",'https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExYnh0NzRob2F4aTR1Z3p3N3ZjMmVwZ2ZubWFjMjdnb2p2eHdrYnhzaSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/oaDcc0LTCuIAiGYrzn/200.webp',"red"

if __name__ == "__main__":
    app.run(debug=True)