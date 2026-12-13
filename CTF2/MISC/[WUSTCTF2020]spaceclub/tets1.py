import binascii
f = open(r"E:\ctf\CTF2\MISC\[WUSTCTF2020]spaceclub\2e26b30256333532b14c91af9c5838c2007e9115f3d005c08436999df5b93c9f.txt", 'r')
data_ = f.readlines()
res = ""
for line in data_:
    if len(line) == 7:
        res += '0'
    elif len(line) == 13:
        res += '1'

print(res)
print(binascii.unhexlify(hex(int(res, 2))[2:]))
