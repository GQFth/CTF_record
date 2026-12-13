#一步步往前面推
import gmpy2
from tqdm import tqdm
with open(r"E:\ctf\crypto\[网鼎杯 2022 青龙组]Grasshopper\output.txt","r")as f:
    f=f.readlines()
k= [int(f[i][-5:],16) for i in range(len(f))]

flag=b'flag{'
for p in tqdm(range(max(k)+1,2**16)):
    if gmpy2.is_prime(p):
        k54=k[4]*gmpy2.invert(k[3],p)%p
        k44=k[3]*gmpy2.invert(k[2],p)%p
        k34=k[2]*gmpy2.invert(k[1],p)%p
        k24=k[1]*gmpy2.invert(k[0],p)%p
        k53=k54 *gmpy2.invert(k44, p)%p
        k43=k44 *gmpy2.invert(k34, p)%p
        k33=k34 *gmpy2.invert(k24, p)%p
        k52=k53 *gmpy2.invert(k43, p)%p
        k42=k43 *gmpy2.invert(k33, p)%p
        k51=k52 *gmpy2.invert(k42, p)%p
        K=[k51,k52,k53,k54,k[4]]
        try:
            for i in range(5,42):
                kx=K[0]*K[1]*K[2]*K[3]*K[4]
                flag+=bytes([k[i]*gmpy2.invert(kx,p)%p])
                grasshopper = flag[-1]
                for j in range(5):
                    K[j] = grasshopper = grasshopper * K[j] % p
                print(flag)
        except:
            continue
