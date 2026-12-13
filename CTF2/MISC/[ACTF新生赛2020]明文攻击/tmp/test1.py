import zipfile, sys

zip_file = "res.zip"
target = "flag.txt"
zf = zipfile.ZipFile(zipfile)

with open(r"", 'rb') as f:
    for p in f:
        p = p.strip()
        try:
            zf.read(target, p=p)
            print("密码: ")