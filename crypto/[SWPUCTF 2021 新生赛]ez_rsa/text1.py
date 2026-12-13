from Crypto.Util.number import bytes_to_long
p = 1325465431
q = 152317153
e = 65537

n=p*q
phi=(p-1)*(q-1)
d=pow(e,-1,phi)
print(d)