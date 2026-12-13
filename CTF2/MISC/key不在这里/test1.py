from urllib.parse import *

s = "10210897103375566531005253102975053545155505050521025256555254995410298561015151985150375568"
res = ""

while len(s):
    if int(s[:3]) < ord('z') + 1:
        res += chr(int(s[:3]))
        s = s[3:]
    else:
        res += chr(int(s[:2]))
        s = s[2:]

print(res)
print(unquote(res))