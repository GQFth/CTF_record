from pwn import *

s = "dd2940c04462b4dd7c450528835cca15"

x = list(map(ord, s))

x[2] = ((x[2] + x[3]) - 50)
x[4] = ((x[2] + x[5]) - 48)
x[30] = ((x[31] + x[9]) - 48)
x[14] = ((x[27] + x[28]) - 97)
for i in range(16):
    a = x[31 - i]
    x[31 - i] = x[i];
    x[i] = a;


print(''.join(map(chr, x)))