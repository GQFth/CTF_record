import base64, string

# 要解密的字符串
s1 = "x2dtJEOmyjacxDemx2eczT5cVS9fVUGvWTuZWjuexjRqy24rV29q"
# 改过之后的Base64表
cnt_new = "ZYXABCDEFGHIJKLMNOPQRSTUVWzyxabcdefghijklmnopqrstuvw0123456789+/"
# 标准Base64表
cnt_old = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
# 使用translate方法进行映射

ans = base64.b64decode(s1.translate(str.maketrans(cnt_new, cnt_old)))
print(ans)