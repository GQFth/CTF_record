from pwn import *

context(os = 'linux', log_level = 'debug')
p = remote('node4.anna.nssctf.cn', '21083')

i = 0
while i < 100:
    p.recvuntil(b'What is')
    ans = p.recvuntil(b'?')

    payload = flat(str(eval(ans[:-1])))

    p.sendline(payload)
    i += 1
p.interactive()