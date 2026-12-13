import string
import hashlib

up_s = string.ascii_uppercase
lo_s = string.ascii_lowercase

for i in up_s:
    for j in lo_s:
        for x in range(0, 10000):
            c = str(x)
            if x < 1000:
                c = '0' * (4 - len(c)) + c
            now = 'flag{' + i + '00' + j + '_P4ssw0rd_N3v3r_F0rg3t_63' + c + '}'
            res = hashlib.md5(now.encode()).hexdigest()
            if res == 'ac7f4d52c3924925aa9c8a7a1f522451':
                print(now)
                exit(0)