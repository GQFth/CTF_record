import hashlib
s = b"71d5fdfe-3395-465a-a055-e5a6abb84510"
s1 = hashlib.md5(b"/fllllllllllllag").hexdigest()
ans = hashlib.md5(s + s1.encode()).hexdigest()
print(ans)