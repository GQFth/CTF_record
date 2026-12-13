import hashlib
print(a := hashlib.md5(b'/fllllllllllllag').hexdigest())
b = b'299bc39c-3f46-47d8-aa79-bff357984e4e'
print(b + a.encode())
print(c := hashlib.md5(b + a.encode()).hexdigest())