import hashlib

s = "施主，此次前来，不知有何贵干?"
print(hashlib.md5(s.encode('utf-8')).hexdigest())