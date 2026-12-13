import string

def solve(c_s, k):
    k = k.upper()
    cnt = set()
    f_k = []
    for ch in k:
        if ch not in cnt:
            cnt.add(ch)
            f_k.append(ch)
    
    f_a = list(string.ascii_uppercase)
    r_l = [ch for ch in f_a if ch not in cnt]
    c_a = f_k + r_l          # 密文字母表（乱序）
    
    # 构建映射：密文字母 -> 明文字母
    m_t = {}
    for plain, cipher in zip(string.ascii_uppercase, c_a):
        m_t[cipher] = plain   # 注意：这里 cipher 是密文对应的字母，plain 是明文对应的字母
    
    # 解密密文串
    p = []
    for ch in c_s:
        if ch.upper() in m_t:
            decrypted = m_t[ch.upper()]
            # 保留原始大小写
            p.append(decrypted if ch.isupper() else decrypted.lower())
        else:
            p.append(ch)      # 非字母原样保留（如大括号、数字）
    return ''.join(p)

if __name__ == '__main__':
    c = "IFRURC{X0S_YP3_JX_HBXV0PA}"
    k = "YOU"
    result = solve(c, k)
    print(result)   # 输出 LITCTF{Y0U_AR3_MY_KEYW0RD}