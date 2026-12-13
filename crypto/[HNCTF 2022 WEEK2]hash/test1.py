from pwn import *
from Crypto.Util.number import *
import hashlib
import itertools
import string

context(os = 'linux', log_level = 'debug')

p = remote('node5.anna.nssctf.cn', '26367')
dict_ = string.ascii_letters + string.digits


p.recvuntil(b'+')
s = p.recvuntil(b')')[:-1].decode()
print(s)

p.recvuntil(b'== ')
sha256_s = p.recvuntil(b'\n')[:-1].decode()
print(sha256_s)

for i in itertools.product(dict_, repeat = 4):
    ans = ''.join(i)
    now = hashlib.sha256((ans + s).encode()).hexdigest()
    if now == sha256_s:
        print(ans, s)
        p.sendlineafter(b'Give me XXXX: ', ans.encode())
        p.interactive()
        exit(0)