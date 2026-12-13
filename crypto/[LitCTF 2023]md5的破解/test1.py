from Crypto.Util.number import *
from hashlib import md5
ascii_md5 = "abcdefghijklmnopqrstuvwxyz0123456789"

for a in ascii_md5:
    for b in ascii_md5:
        for c in ascii_md5:
            for d in ascii_md5:
                flag = 'LitCTF{md5can' + a + b + '3de' + c + 'rypt213thoughcr' + d + 'sh}'
                if md5(flag.encode()).hexdigest() == "496603d6953a15846cd7cc476f146771":
                    print(flag)