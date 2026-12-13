import string
import hashlib

s1 = string.ascii_uppercase
s2 = string.ascii_lowercase
s3 = []
for i in range(0, 10000):
    i = str(i)
    if len(i) != 4:
        s3.append('0' * (4 - len(str(i))) + i)
    else:
        s3.append(i)

for i in s1:
    for j in s2:
        for k in s3:
            s = 'flag{' + i + '00' + j + '_P4ssw0rd_N3v3r_F0rg3t_63' + k + '}'
            print(s)
            if hashlib.md5(s.encode('utf-8')).hexdigest() == 'ac7f4d52c3924925aa9c8a7a1f522451':
                print("OK :", s)
                exit(0)