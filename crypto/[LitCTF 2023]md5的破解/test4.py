import hashlib, string

s = b'LitCTF{md5can3derypt213thoughcrsh}'
res = '496603d6953a15846cd7cc476f146771'
dict_ = "qwertyuiopasdfghjklzxcvbnm0123456789"

for a in dict_:
    for b in dict_:
        for c in dict_:
            for d in dict_:
                new_s = f"LitCTF{{md5can{a}{b}3de{c}rypt213thoughcr{d}sh}}"
                md5_s = hashlib.md5(new_s.encode()).hexdigest()
                if md5_s == res:
                    print(f"Yes: {md5_s}\n{new_s}")
                    exit(0)