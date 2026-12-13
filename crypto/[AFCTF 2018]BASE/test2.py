import base64

file_ = open(r"E:\ctf\crypto\[AFCTF 2018]BASE\flag_encode.txt", 'r').read().strip()

while 1:
	try:
		file_ = base64.b16decode(file_).decode()
	except:
		try:
			file_ = base64.b32decode(file_).decode()
		except:
			try:
				file_ = base64.b64decode(file_).decode()
			except:
				print(f"end : {file_}")
				exit(0)