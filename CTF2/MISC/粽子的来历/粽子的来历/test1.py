import hashlib
s_nums = ["100110100010", "101010010011", "100100100001"]
for s in s_nums:
    print(hashlib.md5(s.encode()).hexdigest())