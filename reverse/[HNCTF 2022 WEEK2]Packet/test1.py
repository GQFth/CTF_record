import base64
s1 = "tLntq1rgE1vqwf8XC19Zmf8Zyxn5Fq=="
s2 = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+/"
s3 = "ABCDEFGHIGKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
ans = base64.b64decode(s1.translate(str.maketrans(s2, s3)))
print(ans.decode())