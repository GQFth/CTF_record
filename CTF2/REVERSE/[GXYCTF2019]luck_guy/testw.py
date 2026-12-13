from pwn import *
s = [0x7F, 0x66, 0x6F, 0x60, 0x67, 0x75, 0x63, 0x69]

ans = list(chr(c) for c in s[::-1])

print(ans, len(ans))

f1 = "GXY{do_not_"

for i in range(8):
    if i % 2:
        ans[i] = chr(ord(ans[i]) - 1)
    ans[i] = chr(ord(ans[i]) - 1)

print(ans := ''.join(ans))
print(f1 + ans)