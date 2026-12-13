import gmpy2
from Crypto.Util.number import *

c = 38127524839835864306737280818907796566475979451567460500065967565655632622992572530918601432256137666695102199970580936307755091109351218835095309766358063857260088937006810056236871014903809290530667071255731805071115169201705265663551734892827553733293929057918850738362888383312352624299108382366714432727
# 发现所有的n都有一个共同的因素，设为p
with open(r"E:\ctf\reverse\[羊城杯 2022]EasyRsa\tempdir\CRYPTO附件\task\output.txt", "r") as f:
    f = f.readlines()

p = int(gmpy2.gcd(int(f[0]), int(f[1])))
q = []
for i in range(len(f)):
    q.append(int(f[i]) // p)
print('q = ', q)

phi = []
d = []
e = 65537
for i in range(len(f)):
    res = (p - 1) * (q[i] - 1)
    b = gmpy2.invert(e, res)
    phi.append(res)
    d.append(b)
for i in range(len(f)):
    c = pow(c, d[11 - i], int(f[11 - i]))

print(long_to_bytes(c))