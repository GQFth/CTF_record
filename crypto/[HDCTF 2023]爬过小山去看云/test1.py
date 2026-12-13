from Crypto.Util.number import *
import gmpy2
import sympy

c = "ymyvzjtxswwktetpyvpfmvcdgywktetpyvpfuedfnzdjsiujvpwktetpyvnzdjpfkjssvacdgywktetpyvnzdjqtincduedfpfkjssne"
nums = [3, 4, 19, 11]

#[user:mumu666]
a = "842084210884024084010124"
s = a.split('0')
l = []
print(s)
for i in s:
    sum = 0
    for j in i:
        sum += eval(j)
    l.append(chr(sum + 64))
print(l)