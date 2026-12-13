s = "t~suiFz{aM{aMsMwsakM`wdw`awo"
for c in s:
    c = ord(c) ^ 0x12
    print(chr(c), end = '')