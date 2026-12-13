from Crypto.Util.number import *
from gmpy2 import *
from tqdm import *

a = 73101304688827564515346974949973801514688319206271902046500036921488731301311
c = 78293161515104296317366169782119919020288033620228629011270781387408756505563
d = 37207943854782934242920295594440274620695938273948375125575487686242348905415
p = 101194790049284589034264952247851014979689350430642214419992564316981817280629

G = (30539694658216287049186009602647603628954716157157860526895528661673536165645,64972626416868540980868991814580825204126662282378873382506584276702563849986)

# S = m*G
S = (98194560294138607903211673286210561363390596541458961277934545796708736630623,58504021112693314176230785309962217759011765879155504422231569879170659690008)


F = GF(p)
dd = F(d*c^4)
A = F(2)*F(a+dd)/F(a-dd)
B = F(4)/F(a-dd)
a = F(3-A^2)/F(3*B^2)
b = F(2*A^3-9*A)/F(27*B^3)


def edwards_to_ECC(x,y):
    x1 = F(x)/F(c)
    y1 = F(y)/F(c)
    # now curve is a*x^2 + y^2 = 1 + dd*x^2*y^2

    x2 = F(1+y1)/F(1-y1)
    y2 = F(x2)/F(x1)
    # now curve is By^2 = x^3 + Ax^2 + x

    x3 = (F(3*x2) + F(A)) / F(3*B)
    y3 = F(y2)/F(B)
    # now curve is y^2 = x^3 + ax + b
    
    return (x3, y3)

def ECC_to_edwards(x,y):
    x2 = ((F(x)*F(3*B)-F(A)))/F(3)
    y2 = F(y)*F(B)
    # now curve is By^2 = x^3 + Ax^2 + x

    x1 = F(x2)/F(y2)
    y1 = F(1) - (F(2) / F(x2+1))
    # now curve is a*x^2 + y^2 = 1 + dd*x^2*y^2

    x_ = F(x1)*F(c)
    y_ = F(y1)*F(c)
    # now curve is a*x^2 + y^2 = c^2(1 + d*x^2*y^2)

    return (x_, y_)

E = EllipticCurve(GF(p),[a,b])
G = edwards_to_ECC(G[0],G[1])
S = edwards_to_ECC(S[0],S[1])

G = E(G)
S = E(S)
print(factor(E.order()-1))


def Pohig_Hellman(P,Q,E):
    factors,exponents = zip(*factor(E.order()))
    primes = [factors[i] ^ exponents[i] for i in range(len(factors))][:-2]
    print(primes)
    dlogs = []
    for fac in primes:
        t = int(int(P.order())//int(fac))
        dlog = discrete_log(t*Q,t*P,operation = "+")
        dlogs += [dlog]
        print("factor:"+ str(fac) +",Discrete_log"+ str(dlog))
    m = crt(dlogs,primes)
    n = prod(primes)
    return m,n

m,n = Pohig_Hellman(G,S,E)
print(long_to_bytes(m))