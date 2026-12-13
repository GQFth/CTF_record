# 3. 五行 Python —— foremost 坏了就用这个
d = open(r'E:\ctf\CTF2\MISC\秘密文件\305df1f78bef4ccfd2a3bd0fe4a6c0d7.pcapng','rb').read()
i = d.find(b'Rar!\x1a\x07')
end = d.find(b'IEND\xae\x42\x60\x82', i)
chunk = d[i : end + 8]      # +8 把 IEND 这 8 字节也包进来