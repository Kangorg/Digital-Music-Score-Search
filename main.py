#Nolan McPherson & Hasanein Farhat

import json

#opens and reads the "maestro-v3.0.0.json" file
with open("maestro-v3.0.0.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# The file "maestro-v3.0.0.json" has 1275 different "keys" with the searchable categories being:
# The composer of the piece "canonical_composer"
# The title of the piece "canonical_title"
# The suggested train/validation/test split "split"
# The year of performance "year"
# The MIDI filename "midi_filename"
# The WAV filename "audio_filename"
# The duration in seconds, based on the MIDI file "duration"

# Python dictionaries are implemented as hash tables
# Prints out the keys of the dictionary data
print(data.keys())

# example of getting a value from "canonical_composer"
# the first "get" expresses which category in the dict to go
# the second "get" expresses which key in that category to return the value of
# runs in O(1) time? Because it's a hash table python does not scan through keys one by one;
# instead, it uses the hash to jump directly to the memory location where that key belongs.
print(data.get("canonical_composer"))
composer_name = data.get("canonical_composer").get("1275")
print(composer_name)
