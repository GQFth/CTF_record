s = "CTFWPEI08732?23DZ"
s = list(map(ord, s))
for c in s:
    if c >= 65 and c <= 92:
        c += 32 # 97 - 65 = 32
    print(chr(c), end = '')
