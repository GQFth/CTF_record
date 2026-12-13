from pwn import *
from base64 import b64decode
from morse3 import *

context(os = 'linux', log_level = 'debug')
p = remote('node1.anna.nssctf.cn', '26075')
p.sendline(b'')

for _ in range(100):
    type = p.recvuntil(b': ')
    quest = p.recvline(drop=True)
    # drop=True去掉换行
    if b'morse' in type:
        answer = Morse(quest.decode()).morseToString().encode()
    elif b'equation' in type:
        answer = str(eval(quest.decode().replace('/', '//'))).encode()
    elif b'hexadecimals' in type:
        answer = bytes.fromhex(quest.decode())
    elif b'Base64' in type:
        answer = b64decode(quest)
    elif b'ascii' in type:
        answer = bytes(map(int, quest.decode().split()))
    p.sendline(answer)
p.interactive()