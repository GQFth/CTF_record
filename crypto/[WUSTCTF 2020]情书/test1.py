from Crypto.Util.number import *

n = 2537
e = 13
d = 937
c = '0156 0821 1616 0041 0140 2130 1616 0793'.split(' ')

p = 43
q = 59
phi = (q - 1) * (p - 1)
flag = []
for i in c:
    m = chr(int(pow(int(i), d, n) + ord('a')))
    flag.append(m)
print(''.join(flag))