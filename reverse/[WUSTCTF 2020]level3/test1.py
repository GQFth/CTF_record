import base64
s = "d2G0ZjLwHjS7DmOzZAY0X2lzX3CoZV9zdNOydO9vZl9yZXZlcnGlfD=="
n64_dict = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
b64_dict = n64_dict
n64_dict = list(n64_dict)

for i in range(10):
    v1 = n64_dict[i]
    n64_dict[i] = n64_dict[19 - i]
    res = 19 - i
    n64_dict[res] = v1
print(n64_dict := ''.join(n64_dict))

ans = base64.b64decode(s.translate(str.maketrans(n64_dict, b64_dict)))
print(ans.decode())