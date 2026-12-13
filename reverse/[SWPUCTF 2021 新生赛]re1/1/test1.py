s = "{34sy_r3v3rs3}"

for c in s:
    if ord(c) == 51:
        print(chr(101), end='')
    elif ord(c) == 52:
        print(chr(97), end='')
    else:
        print(c, end='')
