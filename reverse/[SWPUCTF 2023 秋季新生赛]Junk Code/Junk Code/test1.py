

s = list("NRQ@PC}Vdn4tHV4Yi9cd#\\}jsXz3LMuaaY0}nj]`4a5&WoB4glB7~u")
for i in range(len(s)):
    s[i] = chr(ord(s[i]) ^ (i % 9))
print(''.join(s))