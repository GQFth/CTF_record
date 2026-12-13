# data='Boom_MD5****'
# flag=MD5(data)
# print(flag)
#0618ac93d4631df725bceea74d0*****

import itertools
import string
import hashlib

data = "Boom_MD5"
data_md5 = "0618ac93d4631df725bceea74d0"

for i in itertools.product(string.printable, repeat=4):
    ans = data + ''.join(i)
    m = hashlib.md5()
    m.update(ans.encode())

    if m.hexdigest().startswith(data_md5):
        print(ans)
        print(m.hexdigest())
        break