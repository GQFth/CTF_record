s = "felhaagv{ewtehtehfilnakgw}"

for i in range(1, 26):
    for c in map(ord, s):
        c = c + i
        if c > ord('z'):
            c = c % ord('z') + ord('a')
        print(chr(c), end = '')
    print("")