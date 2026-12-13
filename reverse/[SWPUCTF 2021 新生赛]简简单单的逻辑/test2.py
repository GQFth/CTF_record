list = [47, 138, 127, 57, 117, 188, 51, 143, 17, 84, 42, 135, 76, 105, 28, 169, 25]
res="bcfba4d0038d48bd4b00f82796d393dfec"

flag = ''
for i in range(len(list)):
    # key = (list[i]>>4)+((list[i] & 0xf)<<4)
    # res += str(hex(ord(flag[i])^key))[2:].zfill(2)
    key = (list[i] >> 4) + ((list[i] & 0xf) << 4)
    flag += chr(int(res[2 * i: 2 * i + 2], 16) ^ key)
print(flag)

