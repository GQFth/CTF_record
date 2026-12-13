from math import sqrt
import random
from Crypto.Util.number import *

from tqdm import *
def square_root_of_quadratic_residue(n, modulo):
    def generate_quadratic_field(d, modulo=0):
        """Generate quadratic field number class

        Returns:
            class -- quadratic field number class
        """

        assert (isinstance(modulo, int) and modulo >= 0)

        class QuadraticFieldNumber:
            def __init__(self, x, y):
                self.x = x % modulo
                self.y = y % modulo

            def __mul__(self, another):
                x = self.x * another.x + d * self.y * another.y
                y = self.x * another.y + self.y * another.x
                return self.__class__(x, y)

            def __pow__(self, exponent):
                result = self.__class__(1, 0)
                if exponent:
                    temporary = self.__class__(self.x, self.y)
                    while exponent:
                        if exponent & 1:
                            result *= temporary
                        temporary *= temporary
                        exponent >>= 1
                return result

            def __str__(self):
                return '({}, {} \\sqrt({}))'.format(self.x, self.y, d)

        return QuadraticFieldNumber

    """Square root of quadratic residue

    Solve the square root of quadratic residue using Cipolla's algorithm with Legendre symbol
    Returns:
        int -- if n is a quadratic residue,
                   return x, such that x^{2} = n (mod modulo)
               otherwise, return -1
    """
    if modulo == 2:
        return 1
    if n % modulo == 0:
        return 0
    Legendre = lambda n: pow(n, modulo - 1 >> 1, modulo)
    if Legendre(n) == modulo - 1:
        return -1
    t = 0
    while Legendre(t ** 2 - n) != modulo - 1:
        t += 1
    w = (t ** 2 - n) % modulo
    return (generate_quadratic_field(w, modulo)(t, 1) ** (modulo + 1 >> 1)).x




def quadratic_residues(_p, _c):
    return pow(_c, (_p + 1) // 4, _p)


n = 22114546923564420607945063747927422619774890007937503484905798897563036431278699718161460968350749338680452479484253816646632515078192048118109272532310403715802657061990320170724360874028667484527150185159662403573637809180151665727445208585725264186578429094937215068881079399747998551453944363665401263
c = 7274219309267176700435453490636404568410293850833252412471984274955007037941820465929958008672185817002749418809077052781794306899476543760452010370102811167685901654480233874375880047900499814304539829706786470978714629827690730256369200773772396109793338097451559255985268375731804819829315168807228186
h = 1463929459818798711929811606552273520156490689917243949474579232718301828387871678397965433435537694532920957475947201372279363554005600100100224291888130
hint = 5610276127312766429915480651516095336201056367031530733662980757514427535721885723009367286870294772595629284861923351543396909892645845139050780691701736

p=7978188944281721917675346762662688024956215637910985743919528341260218840175845883409606077817284029791974131874803129578913991032918459169055954652285433
q=2771875556972710686717134709247082675988664212960242457343369939483412814091840772237829687188880816499816840346800074873219817140635298981744456865511
x = [c]
xo=[]
for _ in tqdm(range(24_000)):
    tmp_x, x = x, []
    c = quadratic_residues(q, c)
    for i in tmp_x:
        x1 = square_root_of_quadratic_residue(i, p)
        if x1 not in xo:
            xo.append(x1)
        else:
            continue
        if p-x1 not in xo:
            xo.append(p-x1)
        else:
            continue
        if x1==1or x1 ==p-1 or x1==-1:
            continue
        x+=[x1,p-x1]
    x=list(set(x))
print(x)
x=x[-2:]
print(x)

for i in x:
    for j in [c, q - c]:
        m = crt([i, j], [p, q])
        print(m)

