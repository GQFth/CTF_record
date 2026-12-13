from Crypto.Util.number import *

mask = 0b10100100000010000000100010010100

with open(r'E:\ctf\crypto\[CISCN 2018]oldstreamgame\[CISCN 2018]oldstreamgame', 'rb') as f:
    f = f.read()

c = bytes_to_long(f)
c = bin(c)[2:].zfill(100*8)
print(c)
def solve(c):
    li = []
    for i in range(32):
        temp='1'+''.join(li)+c[:31-len(li)]
        print(temp)
        if int(temp[0])^int(temp[2])^int(temp[5])^int(temp[12])^int(temp[20])^int(temp[24])^int(temp[27])^int(temp[29])==int(c[31-len(li)]):
            li.insert(0,'1')
        else:
            li.insert(0,'0')
    return ''.join(li)
flag = int(solve(c), 2)
print(hex(flag))