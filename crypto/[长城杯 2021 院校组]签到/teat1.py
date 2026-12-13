import base64

s = "5a6d78685a3374585a57786a6232316c5833527658324e6f5957356e5932686c626d64695a544639"

res = bytes.fromhex(s).decode('ascii')

print(res)

ans = base64.b64decode(res)

print(ans)