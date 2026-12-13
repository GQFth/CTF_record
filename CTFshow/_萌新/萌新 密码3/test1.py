s = "MMDDMDMDMMMDDDDMDDMMMMMDDMDMDDM"
s = list(s.strip())

for c in s:
	if c == 'M':
		print('a', end = '')
	else:
		print('b', end = '')
# aabbababaaabbbbabbaaaaabbababba