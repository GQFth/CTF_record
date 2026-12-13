from Crypto.Util.number import *
import base64
code = "0123456789+/abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
flag = "eyD4sN1Qa5Xna7jtnN0RlN5i8lO="
coder = str.maketrans(code, "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789==")
print(flag.translate(coder))
print(base64.b64decode(flag.translate(coder)))