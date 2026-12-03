# Nolan McPherson & Hasanein Farhat

import json
import sorted_array
import AVL

# opens and reads the "maestro-v3.0.0.json" file
# with open("maestro-v3.0.0.json", "r", encoding="utf-8") as file:
#    data = json.load(file)

with open("maestro-v3.0.0.json") as json_file:
    data = json.load(json_file)

# The file "maestro-v3.0.0.json" has 1276 different "keys" with the searchable categories being:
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

# Example of getting a value from "canonical_composer"
# The first "get" expresses which category in the dict to go
# The second "get" expresses which key in that category to return the value of
# It should runs in O(1) time? Because it's a hash table python does not scan through keys one by one;
# Instead, it uses the hash to jump directly to the memory location where that key belongs.
# -print(data.get("canonical_composer"))
# -composer_name = data.get("canonical_composer").get("1275")
# -print(composer_name)

print(data)
duration = data.get("duration")
# WORK ON ME - make duration a list - can just get the values from the dictionary in a list? No, .values() is a view object not a static copy
# Should be in list form now
print(len(duration))
duration_list_view = list(duration.values())
print(duration_list_view)
print(len(duration_list_view))
duration_list = []
i = 0
while i < len(duration):
   duration_list.append(duration.get(str(i)))
   i += 1
print(duration_list)
print(duration_list[1275])
# WORK ON ME - Duration_list is in list form I think but merge_sort still returns None. Need to add/fix return to merge_sort?
print(sorted_array.merge_sort(duration_list))
sorted_duration_list = sorted_array.merge_sort(duration_list)
print(sorted_duration_list)
# New merge sort function
# Takes the data dict which is a column-oriented dict and converts it to a list of row dicts
rows = sorted_array.to_rows(data)
# Sort by duration
sorted_array.merge_sort(rows, key=lambda r: r["duration"])
for r in rows:
    print(r["duration"], r["canonical_composer"], r["canonical_title"], r["split"], r["year"])
# Sort by composer
sorted_array.merge_sort(rows, key=lambda r: r["canonical_composer"])
for r in rows:
    print(r["canonical_composer"], r["duration"], r["canonical_title"], r["split"], r["year"])
        # AVL Tree#
        #create AVL Tree
avl = AVL.AVLTree()
# insert duration values
for i in range(len(duration_list)):
    avl.add(duration_list[i], i)

    print("AVL Tree created successfully")
    #search AVL
    search_value = duration_list[0]
    result = avl.search(avl.root, search_value)

    if result is not None:
        print("Found in AVL Tree:", result.record)
    else:
        print("Not found in AVL tree")
print(avl.height(avl.root))