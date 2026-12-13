import base64

s = "55 21 16 50 105 71 14 27 41 30 34 16 50 111 74 62 5 18 54 52 106 85 31 54 24 111 83 11 38 1 53 17 37 17 35 47 32 52 40 2 9 59 47 54 25 111 77 16 48 26 33 9 55 108 0"
x = 'Z'
flag = s.split()
for i in range(len(flag)):
    x += chr(ord(x[i]) ^ int(flag[i]))

print(base64.b64decode(x).decode())