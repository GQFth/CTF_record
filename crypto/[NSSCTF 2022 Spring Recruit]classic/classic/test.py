s = "ZZJAM{UIXETGR7TMWD42SKTCWEP4AG_mhrlmshnayfihzl}"

def solve_1(text, shift):
    res = []
    for ch in text:
        if 'A' <= ch <= 'Z':
            res.append(chr((ord(ch) - ord('A') - shift) % 26 + ord('A')))
        elif 'a' <= ch <= 'z':
            res.append(chr((ord(ch) - ord('a') - shift) % 26 + ord('a')))
        else:
            res.append(ch)
    return ''.join(res)

def solve(s):
    for c in range(26):
        dec = solve_1(s, c)
        print(f"Shift {c:2d}: {dec}")

if __name__ == '__main__':
    solve(s)