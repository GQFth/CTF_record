from Crypto.Util.number import *
from hashlib import md5
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

c = '91fd1824ddc0a35e845e87f59e53a103334df418e6a65a7d7769699c3ca2119019361cd23a46a61d4e7f6cdff5f5200f586f90b66eabfd8ecff4ddf11ee444d37f80ada0bbe8af09e4fc32c1a51e3f29e2771b51c71d2ba4acb84fda61904b96'
c_t=c[32:]
iv=c[:32]
print(c_t)
print(iv)
def inverse_right_mask(res, shift, mask=0xffffffff, bits=32):
    tmp = res
    for i in range(bits // shift):
        tmp = res ^ tmp >> shift & mask
    return tmp

def inverse_left_mask(res, shift, mask=0xffffffff, bits=32):
    tmp = res
    for i in range(bits // shift):
        tmp = res ^ tmp << shift & mask
    return tmp

def extract_number(y):
    y = y ^ y >> 11
    y = y ^ y << 7 & 2636928640
    y = y ^ y << 15 & 4022730752
    y = y ^ y >> 18
    return y&0xffffffff

def recover(y):
    y = inverse_right_mask(y,18)
    y = inverse_left_mask(y,15,4022730752)
    y = inverse_left_mask(y,7,2636928640)
    y = inverse_right_mask(y,11)
    return y&0xffffffff

state=[0]*624
print(type(state))
f = open("E:\ctf\crypto\[HNCTF 2022 WEEK4]random\output.txt",'r')

for i in range(0,624):
    o=int(f.readline().strip())
    state[i]=recover(o)
print(state)
check=f.readlines()
f.close()
def _int32(x):
    return int(0xFFFFFFFF & x)

def twist(state):              #每624次重新生成数组
        for i in range(0, 624):
            y = _int32((state[i] & 0x80000000) + (state[(i + 1) % 624] & 0x7fffffff))
            state[i] = (y >> 1) ^ state[(i + 397) % 624]

            if y % 2 != 0:
                state[i] = state[i] ^ 0x9908b0df
twist(state)
i=0
def extract_number(state,i):

        y = state[i]
        y = y ^ y >> 11
        y = y ^ y << 7 & 2636928640
        y = y ^ y << 15 & 4022730752            #abcabcbacbabcbbbcbabcabffdccabcceefg
        y = y ^ y >> 18                         #000000000000000000abcabcbacbabcbbbcb
        i = (i + 1) % 624
        return _int32(y),i
list1=[0]*100
for j in range(0,666-624):
    list1[j],i=extract_number(state,i)
print(list1)
kk,_=extract_number(state,i)
print(kk)
key = bytes.fromhex(hex(kk)[2:])
key = md5(key).digest()
cipher = AES.new(key,AES.MODE_CBC,bytes.fromhex(iv))
print(cipher.decrypt(pad(bytes.fromhex(c_t),16)))



