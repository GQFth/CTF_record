from Crypto.Util.strxor import strxor as xor
from Crypto.Util.number import *
import base64
import hashlib

a = 'i03yXzXWe4QTiwJHlUZo6iqEdDkwJVviSOQ7CM3vJmM='
enc_a = '4EnYOhbivTMP5r4VYLA8cwJBFTXIeeKAoNf/3ctgLLA='
enc_flag = '+qyVMEei1eN3YbV/z2kjcaCKngWc2pW2/e7HwpXKaj0='

a = base64.b64decode(a)
enc_a = base64.b64decode(enc_a)
enc_flag = base64.b64decode(enc_flag)
print(f'{a}\n{enc_a}\n{enc_flag}')

def rnd(b: bytes, k: bytes):
    l = b[:16]
    r = b[16:]
    _r = l
    _l = xor.strxor(xor.strxor(r, k), l)
    return _l + _r

def enc(b: bytes, ks):
    c = b
    for i in range(8):
        c = rnd(c, ks[i])
    return c



c1 = xor(enc_a[:16], enc_flag[:16])
flag2 = xor(a[16:], c1)
print(flag2)

c2 = xor(enc_a[16:], enc_flag[16:])
flag1 = xor(xor(xor(c2, flag2), a[:16]), a[16:])
print(flag1)

print(flag1 + flag2)