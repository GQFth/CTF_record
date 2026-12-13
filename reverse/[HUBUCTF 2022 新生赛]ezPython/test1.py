from Crypto.Util.number import *
import base64, base58
import hashlib

s = "M0hBajFITHVLcWV6R1BOcEM5MTR0R0J3eGZVODV6MTJjZUhGZFNHQw=="
ans = int(base58.b58decode(base64.b64decode(s)))
print(ans)
print(flag := long_to_bytes(ans))
flag = hashlib.md5(flag).hexdigest()
print(flag)