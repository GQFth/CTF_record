s = "zMXHz3TIgnxLxJhFAdtZn2fFk3lYCrtPC2l9"
s = list(s)
res = ""
for c in map(ord, s):
    if c >= 97 and c <= 122:
        res += chr(c - 32)
    elif c >= 65 and c <= 90:
        res += chr(c + 32)
    else:
        res += chr(c)
print(res)
