s = "{34sy_r3v3rs3}"
s = list(s)
for i in range(len(s)):
    if ord(s[i]) == 52:
        s[i] = chr(97)
    elif ord(s[i]) == 51:
        s[i] = chr(101)

print(''.join(s))
