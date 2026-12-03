# File for sorted_array - going to try merge-sort

# Recursively splits list S into multiple halves S1 & S2 until S1 & S2 only contains one element
# Then it starts returning all those recursive calls and finally interacting with the merge(S1, S2, S) function
def merge_sort(S, key=lambda x: x):
    n = len(S)
    if n < 2:
        return
    mid = n//2
    S1 = S[0:mid]
    S2 = S[mid:n]
    merge_sort(S1, key)
    merge_sort(S2, key)
    merge(S1, S2, S, key)

# Used for merging and sorting the multiple halves S1 & S2 back together into S
# It does this by comparing the next element of S1 to the next element of S2 and makes a copy of the smaller...
# element and adds it to list S
# "i" represents S1 and "j" represents S2
def merge(S1, S2, S, key=lambda x:x):
    i = j = 0
    while i + j < len(S):
        if j == len(S2) or (i < len(S1) and key(S1[i]) <= key(S2[j])):
            S[i+j] = S1[i]
            i += 1
        else:
            S[i+j] = S2[j]
            j += 1

# Takes the data dict which is a column-oriented dict and converts it to a list of row dicts
def to_rows(data):
    columns = list(data.keys())
    row_ids = data[columns[0]].keys()
    return [{col: data[col][row_id] for col in columns} for row_id in row_ids]
