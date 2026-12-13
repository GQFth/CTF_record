import base64

s = "TlJRQFBBdTs4alsrKFI6MjgwNi5p"
print(a := base64.b64decode(s).decode())
a = list(a)
for i in range(len(a)):
    a[i] = chr(ord(a[i]) + i)

print(''.join(a))