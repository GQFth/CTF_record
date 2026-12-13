s = "XZSDMFLZ"
s = list(s)
a = b = c = ""

while (s):
    a += s[0]
    b += s[1]
    if len(s) > 2:
        c += s[2]
    s = s[3:]

print(news := b + c + a)

for i in range(1, 26):
    for c in news:
        print(chr(ord(c) + i), end = '')
    print("")

