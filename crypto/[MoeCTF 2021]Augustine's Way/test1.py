from Crypto.Util.number import *

s = "npfdug{f3tz_Bv9v5u1of!}"

def solve(c, i):
    if 'a' <= c <= 'z':
        return chr((ord(c) - ord('a') - i) % 26 + ord('a'))
    elif 'A' <= c <= 'Z':
        return chr((ord(c) - ord('A') - i) % 26 + ord('A'))
    else:
        return c  # 数字、标点、花括号等保持不变

for i in range(1, 26):
    now = ''.join(solve(c, i) for c in s)
    if "ctf" in now:
        print(now)
        break


# s = "npfdug"
# s1 = "f3tz"
# s2 = "Bv9v5u1of"


# for i in range(1, 26):
#     now = ''.join(chr(ord(c) - i) for c in s)
#     now2 = ''.join(chr(ord(c) - i) for c in s1)
#     now3 = ''.join(chr(ord(c) - i) for c in s2)

#     if "ctf" in now:
#         print(now + '{' + now2 + '_' + now3 + '!}')
#         break
    