from base64 import *
from pwn import *
from morse3 import *

context(os = 'linux', log_level = 'debug')

p = remote('node1.anna.nssctf.cn', '29104')

p.sendline('Yes')

for _ in range(100):
    ans = p.recvuntil(b': ')
    q = p.recvline(drop=True)
    if b'morse' in ans:
        res = Morse(q.decode()).morseToString().encode()
    elif b'equation' in ans:
        res = str(eval(q.decode().replace('/', '//'))).encode()
    elif b'hexadecimals' in ans:
        res = bytes.fromhex(q.decode())
    elif b'Base64' in ans:
        res = b64decode(q)
    elif b'ascii' in ans:
        res = bytes(map(int, q.decode().split()))
    p.sendline(res)
p.interactive()