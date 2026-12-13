from Crypto.Util.number import *
m = b"kwsbqhS}_aYLH_!WYg+kDIV0yp[k"
x = 6 * [0]
u = b'sdctf{'
flag = b''
for j in range(6):
    x[j] = m[j] ^ u[j]
for i in range(len(m)):
    flag+=long_to_bytes(m[i]^x[i%6])
print(flag)