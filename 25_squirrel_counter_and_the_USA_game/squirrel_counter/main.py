import pandas
data = pandas.read_csv('2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv')

grey_list = 0
red_list = 0
black_list = 0
fur_color = data['Primary Fur Color']
for color in fur_color:
    if color == 'Gray':
        grey_list += 1
    elif color == 'Cinnamon':
        red_list += 1
    elif color == 'Black':
        black_list += 1
    else:
        continue
data_dict = {'fur color': ['gray','black','red'],
             'count': [grey_list,black_list,red_list]
        }
data = pandas.DataFrame(data_dict)
data.to_csv('squirrel_count.csv')
