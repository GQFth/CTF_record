import base64

# flag='NSSCTF{' + base64.b16encode(base64.b32encode(base64.b64encode(var.encode()))) + '}'

flag = "4A5A4C564B36434E4B5241544B5432454E4E32465552324E47424758534D44594C4657564336534D4B5241584F574C4B4B463245365643424F35485649534C584A5A56454B4D4B5049354E47593D3D3D"

print(base64.b64decode(base64.b32decode(base64.b16decode(flag))).decode())

# print(base64.b64decode(flag))
# print(base64.b16decode(flag))
# print(base64.b32decode(base64.b64decode(flag)))