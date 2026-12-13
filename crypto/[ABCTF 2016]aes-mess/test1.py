
c = 'e220eb994c8fc16388dbd60a969d4953f042fc0bce25dbef573cf522636a1ba3fafa1a7c21ff824a5824c5dc4a376e75'

dict_ = {}
lines = open(r'E:\ctf\crypto\[ABCTF 2016]aes-mess\aes.txt').readlines()
for line in lines:
    a, b = line.strip().split(':')
    while len(a) > 0:
        dict_[b[:32]] = a[:16]
        a = a[16:]
        b = b[32:]

print(dict_)
while len(c) > 0:
    print(dict_[c[:32]])
    c = c[32:]

