from Crypto.Util.number import *
import base64

s = "SHpCSEUxRlVzMHp0SFU5Mk5KOUpMME5qcWFKMk5MWDk="
ans = base64.b64decode(s.encode())
print(ans)

s = "TlNTQ1RGe0lfTG92ZV9VX0ZvcmV2ZXJ9=="
ans = base64.b64decode(s.encode())
print(ans)