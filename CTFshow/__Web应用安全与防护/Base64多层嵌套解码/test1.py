import base64
s = "SXpVRlF4TTFVelJtdFNSazB3VTJ4U1UwNXFSWGRVVlZrOWNWYzU="
cntBase64_ = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="

def solve_2(m):
    for a in cntBase64_:
        for b in cntBase64_:
            try:
                res = base64.b64decode(a + b + m).decode()
                if res[:3] == 'aB3' and res[-3:] == 'qW9':
                    return res[3: -3]
            except:
                continue

def solve_4(m):
    for a in cntBase64_:
        for b in cntBase64_:
            for c in cntBase64_:
                try:
                    res = base64.b64decode(a + b + c + m).decode()
                    if res[-5:] == 'xH7jK' and all(ch in cntBase64_ for ch in res[:-5]) :
                        yield res[:-5]
                except:
                    continue

a = base64.b64decode(s).decode()
a = solve_2(a)
a = base64.b64decode(a).decode()[::-1]
for n in solve_4(a):
    try:
        m = base64.b64decode(n).decode()
        if all(32 <= ord(c) <= 126 for c in m):
            print(m)
    except:
        continue
