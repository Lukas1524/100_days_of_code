import requests

params_dict = {
    'amount':10,
    'type':'boolean'
}

question_data = requests.get(url='https://opentdb.com/api.php',params = params_dict)
question_data.raise_for_status()
question_data = question_data.json()
