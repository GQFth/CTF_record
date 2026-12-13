s = "棿棢棢棲棥棷棊棐棁棚棨棨棵棢棌"

ans = ''
for c in s:
	c = ord(c) ^ 987654321
	ans += chr(c % 128)
print(ans)
# NSSCTF{apkYYDS}

