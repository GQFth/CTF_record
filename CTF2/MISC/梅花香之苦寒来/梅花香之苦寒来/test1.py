file_hash = r'E:\ctf\CTF2\MISC\梅花香之苦寒来\梅花香之苦寒来\hash.txt'
with open(file_hash, 'r') as h:
    val = ''.join(h.read().split())
    # raw = h.read()

# cut = raw.find('(')
# if cut != -1:
#     raw = raw[:cut]

# val = ''.join(c for c in raw if c in '0123456789abcdefABCDEF')
# val = val[:len(val) // 2 * 2]


file_res = r"E:\ctf\CTF2\MISC\梅花香之苦寒来\梅花香之苦寒来\res.txt"
with open(file_res, 'w') as re:
    for i in range(0, len(val), 2):
        print(a := chr(int(val[i: i + 2], 16)))
        re.write(a)
