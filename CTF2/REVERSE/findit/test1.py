from pwn import *

a = ['T', 'h', 'i', 's', 'I', 's', 'T', 'h', 'e', 'F', 'l', 'a', 'g', 'H', 'o', 'm', 'e']
b = ['p', 'v', 'k', 'q', '{', 'm', '1', '6', '4', '6', '7', '5', '2', '6', '2', '0', '3', '3', 'l', '4', 'm', '4', '9', 'l', 'n', 'p', '7', 'p', '9', 'm', 'n', 'k', '2', '8', 'k', '7', '5', '}']

print(''.join(a), len(a))

a = list(map(ord, a))
b = list(map(ord, b))
x = [' '] * 17

for i in range(17):
    if ((a[i] < ord('I') and a[i] >= ord('A')) or (a[i] < ord('i') and a[i] >= ord('a'))):
        x[i] = a[i] + 18
    elif ((a[i] >= ord('A') and a[i] <= ord('Z')) or (a[i] >= ord('a') and a[i] <= ord('z'))):
        x[i] = a[i] - ord('\b')
    else:
        x[i] = a[i]

print(''.join(map(chr, x)))


m = x[:]
y = [0] * 38

for i2 in range(38):
    if ((b[i2] >= ord('A') and b[i2] <= ord('Z')) or (b[i2] >= ord('a') and b[i2] <= ord('z'))):
        y[i2] =  b[i2] + 16
        if ((y[i2] > ord('Z') and y[i2] < ord('a')) or y[i2] >= ord('z')):
            y[i2] = y[i2] - 26
    else:
        y[i2] = b[i2];

print(''.join(map(chr, y)))