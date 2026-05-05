list = [
    ("Lastname1", "Firstname1"),
    ("Lastname2", "Firstname2"),
    ("Lastname3", "Firstname3"),
    ("Lastname4", "Firstname4"),
]


list2 = []
for name in list:
    new_touple = (name[1], name[0])
    list2.append(new_touple)

sorted = sorted(list2)

print(sorted)