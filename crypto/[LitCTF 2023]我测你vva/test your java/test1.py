s = "HYEQJvPZ~X@+Bp"
for i, j in enumerate(s):
    if i % 2 == 0:
        print(chr(ord(j) - i), end = '')
    else:
        print(chr(ord(j) + i), end = '')
