strg = input('Enter a word to maximum 10 characters: ')

length = len(strg)

if length == 10:
    print(strg[9]+strg[8]+strg[7]+strg[6]+strg[5]+strg[4]+strg[3]+strg[2]+strg[1]+strg[0])
elif length == 9:
    print(strg[8]+strg[7]+strg[6]+strg[5]+strg[4]+strg[3]+strg[2]+strg[1]+strg[0])
elif length == 8:
    print(strg[7]+strg[6]+strg[5]+strg[4]+strg[3]+strg[2]+strg[1]+strg[0])
elif length == 7:
    print(strg[6]+strg[5]+strg[4]+strg[3]+strg[2]+strg[1]+strg[0])
elif length == 6:
    print(strg[5]+strg[4]+strg[3]+strg[2]+strg[1]+strg[0])
elif length == 5:
    print(strg[4]+strg[3]+strg[2]+strg[1]+strg[0])
elif length == 4:
    print(strg[3]+strg[2]+strg[1]+strg[0])
elif length == 3:
    print(strg[2]+strg[1]+strg[0])
elif length == 2:
    print(strg[1]+strg[0])
elif length == 1:
    print(strg)
else:
    print('something went wrong...')
