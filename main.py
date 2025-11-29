import json

with open('database.json', 'r') as js:
    a = json.load(js)

print('last a =', a['a'])

a["a"] = input("a = ")

with open('database.json', 'w') as jf:
    json.dump(a, jf)
