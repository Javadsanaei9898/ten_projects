randlist = ['dog','cat','rat','lion','cheeta','dog']

newlist = []

for item in randlist:
    if item not in newlist:
        newlist.append(item)

print(newlist)