import base64

s = "TnNTY1RmLnBocA=="
ans = base64.b64decode(s)
print(ans)
print(ans.decode())