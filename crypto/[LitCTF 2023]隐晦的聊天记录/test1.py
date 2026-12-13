from Crypto.Util.number import *

s = 0x6c73d5240a948c86981bc294814d
s1 = "attack at dawn"
s2 = "Monday or Thur"

c1 = int.from_bytes(s1.encode())
print(c1)
c2 = int.from_bytes(s2.encode())
print(c2)

ans = s ^ c1
res = ans ^ c2

print(res)
print(hex(res))