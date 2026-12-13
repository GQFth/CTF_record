import hashlib   
for i in range(32,127):
    for j in range(32,127):
        for k in range(32,127):
            m=hashlib.md5()
            m.update(b'TASC'+bytes([i])+b'O3RJMV'+bytes([j])+b'WDJKX'+bytes([k])+b'ZM')
            des=m.hexdigest()
            if 'e9032' in des and 'da' in des and '911513' in des:
                print(des)