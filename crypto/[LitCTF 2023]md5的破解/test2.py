import string
import hashlib

m = "496603d6953a15846cd7cc476f146771"
fake_flag = "LitCTF{md5can3derypt213thoughcrsh}"
dic = string.ascii_lowercase + string.digits

for i in dic:
    for j in dic:
        for k in dic:
            for l in dic:
                s = f"LitCTF{{md5can{i}{j}3de{k}rypt213thoughcr{l}sh}}"
                if hashlib.md5(s.encode()).hexdigest() == '496603d6953a15846cd7cc476f146771':
                    print('OK: ', s)
                    exit(0)