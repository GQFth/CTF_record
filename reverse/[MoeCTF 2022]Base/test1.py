from Crypto.Util.number import *
import base64

s = "1wX/yRrA4RfR2wj72Qv52x3L5qa="
s1 = "abcdefghijklmnopqrstuvwxyz0123456789+/ABCDEFGHIJKLMNOPQRSTUVWXYZ"
s2 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

ans = base64.b64decode(s.translate(str.maketrans(s1, s2)))
print(ans)