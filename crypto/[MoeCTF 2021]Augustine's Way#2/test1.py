s = "eg][l^sdm(i)YfWqq-u"
for i in range(1, 128):
    flag = ''
    for k in s:
        flag += chr((ord(k) - i) % 128)
    print(flag)