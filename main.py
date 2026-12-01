import json
print("hello world")

#opens and reads the "maestro-v3.0.0.json" file
with open("maestro-v3.0.0.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# the file "maestro-v3.0.0.json" has 1275 different "keys" with the searchable fields being:
# the composer of the piece "canonical_composer"
#
print(data)
print(data.keys())

