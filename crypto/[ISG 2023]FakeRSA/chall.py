from Crypto.Util.number import *
#flag = b"ISG{***************************************************}"
m = bytes_to_long(flag)
p, q = getPrime(1024), getPrime(1024)
N = p * q
e = 0x10001

g = getRandomInteger(2048) % N
r_1 = getRandomInteger(2048) % N
r_2 = getRandomInteger(2048) % N
g_1 = pow(g, r_1*(p-1), N)
g_2 = pow(g, r_2*(q-1), N)
sk = g_1, g_2
s_1 = pow(2, r_1, N)
s_2 = pow(2, r_2, N)
c_1 = pow(m, e, N) * pow(g_1, s_1, N) % N
c_2 = pow(m, e, N) * pow(g_2, s_2, N) % N
with open("info_leak.txt", 'w') as f:
    f.write(f"N = {N}\n")
    f.write(f"e = {e}\n")
    f.write(f"c_1 = {c_1}\n")
    f.write(f"c_2 = {c_2}\n")
    f.write(f"g_1 = {g_1}\n")
    f.write(f"g_2 = {g_2}\n")