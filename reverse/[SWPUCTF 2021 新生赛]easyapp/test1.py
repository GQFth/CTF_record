text = '棿棢棢棲棥棷棊棐棁棚棨棨棵棢棌'
key = 987654321
flag = ''

for i in range(len(text)):
    flag += chr((ord(text[i]) ^ key) % 128)

print(flag)