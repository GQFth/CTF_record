from pwn import *
from Crypto.Util.number import *

p = remote('node5.anna.nssctf.cn', '25963')
def str2hex(strs):
    return hex(bytes_to_long(strs.encode()))[2:]

s = '0'*32 + '0'*15
flag = ''
i=0

while True:
    p.sendlineafter("function:", str2hex(s))
    res = p.recvuntil("\n")[:96]
    f=0
    for j in range(32,127):
        tmp = '0'*(47-i) + flag + chr(j)
        p.sendlineafter("function:", str2hex(tmp))
        res2 = p.recvuntil("\n")[:96]
        if res == res2:
            flag += chr(j)
            print(flag)
            s = s[:-1]
            f=1
            i+=1
            break
    if f==0:
        break
p.close()