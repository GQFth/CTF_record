import base64
import string

# 要解密的字符串
str1 = "x2dtJEOmyjacxDemx2eczT5cVS9fVUGvWTuZWjuexjRqy24rV29q"

# 改过之后的Base64表
s1 = "ZYXABCDEFGHIJKLMNOPQRSTUVWzyxabcdefghijklmnopqrstuvw0123456789+/"
# 标准Base64表
s2 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"

# 使用translate方法进行映射
decoded_str = base64.b64decode(s1.translate(str.maketrans(s1, s2)))
print(decoded_str)