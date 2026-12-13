import string
import hashlib

s1 = string.ascii_uppercase
s2 = string.ascii_lowercase
s3 = []

for i in range(10000):
    c = str(i)
    if len(c) < 4:
        c = '0' * (4 - len(c)) + c
    s3.append(c)

for i in s1:
    for j in s2:
        for k in s3:
            s = 'flag{' + i + '00' + j + '_P4ssw0rd_N3v3r_F0rg3t_63' + k + '}'
            if hashlib.md5(s.encode()).hexdigest() == "ac7f4d52c3924925aa9c8a7a1f522451":
                print(s)
                exit(0)
