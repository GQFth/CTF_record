from pwn import *
s = [65, 67, 84, 70, 123, 125]

print(''.join(map(chr, s)))
s_1 = "Qsw3sj_lz4_Ujw@l"

for c in map(ord, s_1):
    if not (c > 64 and c <= 90) and not (c > 96 and c <= 122):
        print(chr(c), end = '')
        continue
    for c_i in range(32, 97 + 26 + 1):
        if c_i > 64 and c_i <= 90:
            if ((c_i - 51) % 26 + 65) == c:
                print(chr(c_i), end = '')
                break
        if c_i > 96 and c_i <= 122:
            if ((c_i - 79) % 26 + 97) == c:
                print(chr(c_i), end = '')
                break
