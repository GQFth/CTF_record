import base64
from Crypto.Util.number import getPrime,long_to_bytes,bytes_to_long
from Crypto.Cipher import AES
import hashlib
with open(r"E:\ctf\crypto\[CISCN 2018]sm\ps", "r") as f:
    p=f.readlines()
s=[]
for i in range(len(p)):
    x=0
    a=int(p[i])
    while a%2==0:
        x+=1
        a=a>>1
    s.append(x)
#s序列表示数组中的每个数的最后有几个零
r= int(open(r"E:\ctf\crypto\[CISCN 2018]sm\r","r").read())
bchoose=[0]*512
for i in range(512-1,-1,-1):
    if (r>>(511-i))%2==1:
        r=r^int(p[s.index(511-i)])
        bchoose[s.index(511-i)]=1
    else:
        bchoose[s.index(511-i)]=0
choose=''
for i in bchoose:
    choose+=str(i)
choose=int(choose,2)
key=long_to_bytes(int(hashlib.md5(long_to_bytes(choose)).hexdigest(),16))
aes_obj = AES.new(key, AES.MODE_ECB)
ef = open(r"E:\ctf\crypto\[CISCN 2018]sm\ef","r").read().encode()
ef=base64.b64decode(ef)
flag=aes_obj.decrypt(ef)
print(flag)