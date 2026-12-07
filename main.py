# Nolan McPherson & Hasanein Farhat

import json
import sorted_array
import AVL
import timeit

# opens and reads the "maestro-v3.0.0.json" file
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
#print(data.keys())
# Prints all of data
#print(data)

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
print(len(rows))
rows.pop(0)
print(len(rows))
print("shows rows[0] before insert")
print(rows[0])
rows.insert(0, rows[1274])
print("shows rows[0] after insert")
print(rows[0])
        # AVL Tree#
        #create AVL Tree
avl = AVL.AVLTree()
# insert duration values
for i in range(len(rows)):
    avl.add(int(rows[i].get("duration")), i)

    print("AVL Tree created successfully")
    #search AVL
    search_value = int(rows[i].get("duration"))
    result = avl.search(avl.root, search_value)

    if result is not None:
        print("Found in AVL Tree:", result.record)
    else:
        print("Not found in AVL tree")
print("Height of the AVL tree: " + str(avl.height(avl.root)))
i = 0
while i < 600:
    avl.remove(i)
    i += 1
print("Height of the AVL tree: " + str(avl.height(avl.root)))
