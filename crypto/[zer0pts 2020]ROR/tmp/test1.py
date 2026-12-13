from Crypto.Util.number import *

f = open(r'E:\ctf\reverse+crypto\[zer0pts 2020]ROR\tmp\chall.txt', 'r').readlines()
s = ''
for i in f:
    s += bin(int(i.strip()))[-1]

print(long_to_bytes(int(s[::-1], 2)).decode())
