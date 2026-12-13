from pwn import *

s = [0x7F, 0x66, 0x6F, 0x60, 0x67, 0x75, 0x63, 0x69]
ans = list("")
for i in range(len(s) - 1, -1, -1):
    ans += chr(s[i])
print(ans, len(ans))

for i in range(8):
    if i % 2 == 1:
        ans[i] = chr(ord(ans[i]) - 1)
    ans[i] = chr(ord(ans[i]) - 1)
print(''.join(ans))
print("GXY{do_not_" + ''.join(ans))