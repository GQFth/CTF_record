from Crypto.Util.number import *
from Crypto.PublicKey.RSA import importKey
import base64
import gmpy2
import sympy
import math

path = r"E:\ctf\reverse+crypto\[柏鹭杯 2021]试试大数据分解"
rsa = importKey(open(path + '\\public.pem', 'rb').read())

n = rsa.n
print(n)

# p, q = sympy.factorint(rsa.n)
# print(p, q)

p = 948539437740472240970258995719507356652939947
q = 1033916782753483187367063564275935620987269651

d = gmpy2.invert(rsa.e, (p - 1) * (q - 1))
enc1 = base64.b64decode(open(path + '\\flag.enc1').read())
m1 = long_to_bytes(gmpy2.powmod(bytes_to_long(enc1), d, rsa.n))
print(m1)

enc2 = base64.b64decode(open(path + '\\flag.enc2').read())
m2 = long_to_bytes(gmpy2.powmod(bytes_to_long(enc2), d, rsa.n))
print(m2)

enc3 = base64.b64decode(open(path + '\\flag.enc3').read())
m3 = long_to_bytes(gmpy2.powmod(bytes_to_long(enc3), d, rsa.n))
print(m3)

enc4 = base64.b64decode(open(path + '\\flag.enc4').read())
m4 = long_to_bytes(gmpy2.powmod(bytes_to_long(enc4), d, rsa.n))
print(m4)


print(bytes.fromhex((m1[-22:] + m2[-22:] + m3[-22:] + m4[-20:]).decode()))