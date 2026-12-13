from Crypto.Util.number import *
import gmpy2
e = 65537
with open(r"E:\ctf\crypto\[b01lers 2020]Safety in numbers\flag.enc", 'rb') as f:
    c = int.from_bytes(f.read(), byteorder = 'little')
    s = gmpy2.iroot(c, e)[0]
    print(s)
    print(long_to_bytes(s)[::-1].decode())