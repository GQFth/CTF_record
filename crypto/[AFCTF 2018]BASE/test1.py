import base64

with open(r"E:\ctf\crypto\[AFCTF 2018]BASE\flag_encode.txt", 'r') as f:
    file_ = f.read().strip()

while 1:
    try:
        file_ = base64.b64decode(file_).decode()
    except:
        try:
            file_ = base64.b32decode(file_).decode()
        except:
            try:
                file_ = base64.b16decode(file_).decode()
            except:
                print(f"end !\n{file_}")
                break