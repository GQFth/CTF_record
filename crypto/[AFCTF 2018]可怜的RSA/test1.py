from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import numpy
import gmpy2
import binascii
import base64
import sympy

with open(r'E:\ctf\reverse+crypto\[AFCTF 2018]可怜的RSA\public.key', 'rb') as f:
    pubilc_key = f.read()

key = RSA.import_key(pubilc_key)
n = key.n
e = key.e

print(f"n = {n}")
print(f"e = {e}")
print(f"n's bit_len = {n.bit_length()}")


p, q = sympy.factorint(n).keys()
print(f"p = {p}")
print(f"q = {q}")

phi = (p - 1) * (q - 1)
d = gmpy2.powmod(e, -1, phi)

privatekey = RSA.construct((int(n), int(e), int(d), int(p), int(q)))
rsa = PKCS1_OAEP.new(privatekey)

m = rsa.decrypt(base64.b64decode(open(r'E:\ctf\reverse+crypto\[AFCTF 2018]可怜的RSA\flag.enc', 'rb').read())).decode()

print(f'm = {m}')