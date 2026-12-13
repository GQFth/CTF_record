from Crypto.Util.number import *
import gmpy2
import base64
from random import getrandbits
import string

def encrypt(message,a,b,m):
    return bytes([(i*a+b)%m for i in message])

def decrypt(message,a,b,m):
    return bytes([(i*a-b)%m for i in message])


c = b'y\xba\xba\xea\xc7\x11\xc2\xc7\xcb\xd8ZV\xd8ZVp\xb1\xb1\xd8\x19\xa4V\xa4\x19\x8aM\xa83g\xd8&\x19\xdc'

for a in range(256):
    for b in range(256):
        flag = decrypt(c, a, b, 1 << 8)
        if b'NSSCTF' in flag or b'flag' in flag:
            print(f'a = {a}\nb = {b}\nflag = {flag}')
            exit(0)
