from Crypto.Util.number import *

p = 324556397741108806830285502585098109678766437252172614832253074632331911859471735318636292671562523
c = 141624663734155235543198856069652171779130720945875442624943917912062658275440028763836569215230250

table = "01234567"
n = 80
flag_LHS = b'NSSCTF{' + b'0' * n + b'}'

OFFSET = -3

mylhs = (c - bytes_to_long(flag_LHS)) % p
M = [[0 for i in range(n + 2)] for i in range(n + 2)]

for i in range(n):
    M[i][i] = 1
    M[i][n + 1] = 256 ^ (n - 1)
    M[n][n] = OFFSET

M[n][n] = 1
M[n][n + 1] = -mylhs
M[n + 1][n + 1] = p

