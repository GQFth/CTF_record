from Crypto.Util.number import *
from pwn import *
import gmpy2
import sympy

context(os = 'linux', log_level = 'debug')
p = remote('node4.anna.nssctf.cn', '23985')

# n = 61778769454583921239595638752709353872947774308461865794945517773946359622933575220045265083623456271606631407867222015126092871531894396759273870207246903940861043989069590550647869953761981395167638680798811419086971347698393150854730749435585345091351800520623912368607975778379182755849074369124146518927
# e = 14
# c = 42379581741913117905376810929209535765048042030554232508386665668163791988611811297731673852781570398423475619435054144201449703308733358261189153637734022067344375514791570975204607974632934329381165534856032227399759272043902839562520955253212319067453462927077510823191345553726725528831435395434283307882
# p, q = sympy.factorint(n).keys()
# print(f'p = {p}\nq = {q}')

p.recvuntil(b'n: ')
n = p.recvuntil(b'\n')[:-1].decode()
n = int(n)

def chince_2():
    p.sendline(b'2')
    p.recvuntil(b'Cipher_')
    e = int(p.recvuntil(b':')[:-1].decode())
    
    p.recvuntil(b' ')
    c = int(p.recvuntil(b'\n')[:-1].decode())
    return e, c

def attack():
    e1, c1 = chince_2()
    e2, c2 = chince_2()

    g, x, y = gmpy2.gcdext(e1, e2)

    m = gmpy2.powmod(c1, x, n) * gmpy2.powmod(c2, y, n) % n
    m = gmpy2.iroot(m, 2)[0]

    return long_to_bytes(m)

def get_flag():
    m = attack()
    print(m)
    p.sendline('1')
    p.sendline(m)
    return p.recvline().decode()

while True:
    flag = get_flag()
    if 'NSS' in flag:
        print(flag)
        exit(0)