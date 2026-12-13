import string
from itertools import *
import hashlib

table = string.ascii_letters
hash = "b5e62abe84"
c = [200,161,198,157,173,169,199,150,105,163,193,175,173,194,135,131,135,225]

flag = ''
for i in product(table,repeat=4):
    s = "".join(i)
    h1 = hashlib.md5(s.encode()).hexdigest()
    h2 = hashlib.md5(h1.encode()).hexdigest()
    if h2[:10] == hash:
        #print("seed =",s)
        #print("key =",h2)
        for j in range(len(c)):
           flag += chr(int(c[j]) - ord(h2[j]))

print(flag)
