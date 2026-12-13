import base64

s = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
s = list(s)
for i in range(10):
	s[i], s[19 - i] = s[19 - i], s[i]

print(''.join(s))

