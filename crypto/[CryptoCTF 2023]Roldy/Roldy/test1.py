from Crypto.Util.number import *
from pwn import *
from tqdm import *

sh = remote('node4.anna.nssctf.cn', 26990)
sh.recvuntil(b"Generating parameters, please wait...")

#part1 get flag_enc
sh.sendline(b"e")
sh.recvuntil(b"params) = ")
C = eval(sh.recvline().strip().decode())


#part2 binary_search
for i in range(len(C)):
    left = 0
    right = 2**128
    for j in trange(128):
        temp = (left+right)//2
        sh.recvuntil(b"[Q]uit")
        sh.sendline(b"t")
        sh.recvuntil(b"Please send your message to encrypt: ")
        sh.sendline(long_to_bytes(temp))
        sh.recvuntil(b"C = ")
        ans = eval(sh.recvline().strip().decode())[0]
        if(abs(ans - C[i]) <= 1):
            print(long_to_bytes(temp))
            break
        if(ans < C[i]):
            left = temp
        else:
            right = temp


#NSSCTF{8ce5d404-e7c2-46c7-985d-bc5a74a4eb8c}