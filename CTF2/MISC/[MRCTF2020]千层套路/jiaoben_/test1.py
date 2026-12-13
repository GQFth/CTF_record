import zipfile
import os
import sys
sys.setrecursionlimit(10000)

def pass_(zip_path):
    if not os.path.exists(zip_path):
        print(f"File {zip_path} does not exist")
        return

    zip_name = os.path.basename(zip_path)
    base_name = os.path.splitext(zip_name)[0]

    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(pwd=base_name.encode())
            print(f"Successfully extarcted {zip_path} with password: {base_name}")
            for file_ in zip_ref.namelist():
                new_zip_path = os.path.join(os.getcwd(), file_)
                if zipfile.is_zipfile(new_zip_path):
                    pass_(new_zip_path)
                else:
                    print(f"Extracted file {file_} is not a zip file.")
    except RuntimeError as e:
        print(f"failed to extract {zip_path}: {e}")


zip_patt = r"E:\ctf\CTF2\MISC\[MRCTF2020]千层套路\0573.zip"
pass_(zip_patt)