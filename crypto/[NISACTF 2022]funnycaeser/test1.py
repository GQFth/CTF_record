import string

cipher = r'NRQ;P<uLliW^(XQ/QT\NDh'
caesar5 = ''
for i in range(len(cipher)):
    if cipher[i] in string.ascii_lowercase:
        caesar5 += string.ascii_lowercase[string.ascii_lowercase.index(cipher[i]) - 5 % len(string.ascii_lowercase)]
    elif cipher[i] in string.ascii_uppercase:
        caesar5 += string.ascii_uppercase[(string.ascii_uppercase.index(cipher[i]) - 5) % len(string.ascii_uppercase)]
    else:
        caesar5 += cipher[i]
    
flag = ''
for i in range(len(caesar5)):
    flag += chr(ord(caesar5[i]) + i + 5)
print(flag)