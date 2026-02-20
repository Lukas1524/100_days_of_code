import turtle
import pandas
screen = turtle.Screen()
screen.addshape('blank_states_img.gif')
turtle_1 = turtle.Turtle()
turtle_2 = turtle.Turtle()
turtle_2.up()
turtle_2.hideturtle()
turtle_1.shape('blank_states_img.gif')
states_of_america = pandas.read_csv('50_states.csv')
states_entered = []
states_to_learn = ['States to learn']
state_list= states_of_america['state'].to_list()
while len(states_entered) != 50:
    answer_state = screen.textinput(title = f'{len(states_entered)}/50 States correct',prompt = "What is another State's name").title()
    x_coord = states_of_america['x'].to_list()
    y_coord = states_of_america['y'].to_list()
    if answer_state == 'Exit':
        break
    if answer_state in state_list :
        if answer_state not in states_entered:
            index = state_list.index(answer_state)
            final_x = x_coord[index]
            final_y = y_coord[index]
            turtle_2.goto(final_x,final_y)
            turtle_2.write(answer_state)
            states_entered.append(answer_state)

states_to_learn = [state for state in state_list if state not in states_entered]
learn_these_american_states = pandas.DataFrame(states_to_learn)
learn_these_american_states.to_csv('states_to_learn.csv')

