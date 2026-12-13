s = """
6C 71 6E 7F 71 86 6E 3C
3F 7E 7E 74 6E 6A 6E 6C  70 40 6C 7D 88
"""

data = bytearray(bytes.fromhex(s))

for i in range(1, 17):
    res = bytes((c - i) & 0xFF for c in data)
    print(i, res)
