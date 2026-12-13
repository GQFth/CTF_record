s = """
0D 26 49 45 2A 17 78 44  2B 6C 5D 5E 45 12 2F 17
2B 44 6F 6E 56 09 5F 45  47 73 26 0A 0D 13 17 48
42 01 40 4D 0C 02 69
"""

data = bytearray(bytes.fromhex(s))

v4 = 4
for i in range(len(data) - 1, -1, -1):
    data[i] ^= v4
    v4 = data[i]

print(data.decode())