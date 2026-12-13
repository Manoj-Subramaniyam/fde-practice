#change the json values in different format and confirm the error


import json


json_file_path = 'data/invoicesfiltered.json'
with open(json_file_path, 'r') as json_file:
    data = json.load(json_file)

#key Error
try:
    for item in data:
        item['amount1']  # This will raise a KeyError if 'value' key does not exist
except KeyError as e:
    print(f"Key Error occurred: {e}")


# Type Error: adding a string (from the json file) and an int
try:
    total = data[0]['amount'] + 50
except TypeError as e:
    print(f"Type Error occurred: {e}")

