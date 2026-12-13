from Crypto.Util.number import *
def dec(c):
    a = inverse((ord('c') - ord('t')), 256) * (c[3] - c[4]) % 256
    b = (c[0] - ord('m') * a) % 256
    print(f'a = {a}, b = {b}')
    print(bytes(list(map(lambda x : (x - b) * inverse(a, 256) % 256, c))))
    return
c = long_to_bytes(23904604480218951222924468885892706253385766083586197703800132687872601727899557854623831975886365472122)
dec(c)