#read the json file in reverse order

import json

json_file_path = 'data/invoicesfiltered.json'
data = []
with open(json_file_path, 'r') as json_file:
    data = json.load(json_file)

# Reverse the order of the data
data.reverse()
print(data)