s = "kanbbrgghjl{zb____}vtlaln"
ss = list(s)

a = b = c = ''
while (ss):
    a += ss[0]
    if (len(ss) > 1):
        b += ss[1]
    if (len(ss) > 2):
        c += ss[2]
    ss = ss[3:]

print(c + b + a)