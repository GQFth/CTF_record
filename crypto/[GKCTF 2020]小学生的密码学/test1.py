from Crypto.Util.number import *
import base64
import gmpy2
import sympy
from z3 import *

s = 'welcylk'
a1 = inverse(11, 26)

ans = ""
for c in s:
    d = ord(c) - ord('a')
    num = (a1 * (d - 6)) % 26
    ans += chr(num + ord('a'))

print(ans)

print(base64.b64encode(ans.encode()).decode())
