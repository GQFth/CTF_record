s = "LQQAVDyZMP]3q]emmf]uc{]vm]glap{rv]dnce"
s = list(s)
for i in range(len(s)):
    s[i] = chr(ord(s[i]) ^ 2)
print(''.join(s))