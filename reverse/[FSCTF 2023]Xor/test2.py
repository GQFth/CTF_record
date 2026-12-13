s = "t~suiFz{aM{aMsMwsakM`wdw`awo"
print(len(s))
s = list(map(ord, s))

s.append(18)

for i in range(len(s)):
    s[i] ^= 0x12

print(''.join(map(chr, s)))