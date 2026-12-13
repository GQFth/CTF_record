flag = [35, 21, 37, 83, 8, 26, 89, 56, 18, 106, 57, 49, 39, 91, 11, 19, 19, 8, 92, 51, 11, 53, 97, 1, 81, 31, 16, 92]
key = "Flag{This_a_Flag}"
res = []
for i in range(len(flag)):
    res += [flag[i] ^ ord(key[i % len(key)])]
print(res)
for i in res:
    print(chr(i), end = '')