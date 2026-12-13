# -*- coding: utf-8 -*-
"""
赛项高频脚本库 —— 忘了怎么写的时候，直接把这里面的函数复制过去改参数。
运行：python 脚本库_高频.py
位置：E:\\ctf\\脚本库_高频.py

设计原则：
  1. 每个函数只做一件事，输入输出都简单到能一眼看懂
  2. 全部用标准库，不依赖第三方（二维码拼接除外，需要 PIL）
  3. 赛场上把整个文件拷到题目目录，改最后两行的路径就能用
"""

import base64
import binascii
import itertools
import string
import zipfile


# ============================================================
# 1. 凯撒 / 变异凯撒
# ============================================================
def caesar_bruteforce(s, printable_only=True):
    """普通凯撒：偏移 1~25 全部试一遍"""
    out = []
    for k in range(1, 26):
        t = "".join(chr((ord(c) - k - 32) % 95 + 32) if 32 <= ord(c) < 127 else c for c in s)
        if printable_only and not all(32 <= ord(c) < 127 for c in t):
            continue
        out.append((k, t))
    return out


def caesar_variation(s, start=1, step=1, mode="add", limit=40):
    """
    变异凯撒：偏移量逐位递增（或递减）。
    这是赛项里最常见的一种——普通凯撒试不出来时先试它。

    s     : 密文
    start : 起始偏移
    step  : 每位的增量（一般为 1 或 -1）
    mode  : "add" 表示 密文+偏移=明文；"sub" 表示 密文-偏移=明文
    limit : 最多试多少组起始值
    """
    out = []
    for k0 in range(start, start + limit):
        k = k0
        buf = []
        for c in s:
            if mode == "add":
                buf.append(chr((ord(c) + k - 32) % 95 + 32))
            else:
                buf.append(chr((ord(c) - k - 32) % 95 + 32))
            k += step
        out.append((k0, "".join(buf)))
    return out


def caesar_score(cands, keywords=("flag", "ctf", "{")):
    """给爆破结果打分，含关键词的排前面"""
    def score(t):
        return sum(1 for kw in keywords if kw in t.lower())
    return sorted(cands, key=lambda x: -score(x[1]))


# ============================================================
# 2. 栅栏密码（篱笆墙）
# ============================================================
def fence_decrypt(s, k):
    """
    栅栏密码解密：把密文按列填回 k 栏，再按行读出。
    这是最常见的"分栏"实现。
    """
    n = len(s)
    rows = (n + k - 1) // k
    # 每列实际字符数
    col_len = [rows if i < n % k or n % k == 0 else rows - 1 for i in range(k)]
    if n % k != 0:
        col_len = [rows if i < n % k else rows - 1 for i in range(k)]
    else:
        col_len = [rows] * k

    cols = []
    idx = 0
    for L in col_len:
        cols.append(s[idx:idx + L])
        idx += L

    res = []
    for r in range(rows):
        for c in range(k):
            if r < len(cols[c]):
                res.append(cols[c][r])
    return "".join(res)


def fence_bruteforce(s, maxk=20, keywords=("flag", "ctf", "{")):
    """栅栏密码：key 从 2 试到 maxk"""
    out = []
    for k in range(2, maxk + 1):
        t = fence_decrypt(s, k)
        out.append((k, t))
    return caesar_score(out, keywords)


# ============================================================
# 3. base64 隐写
# ============================================================
B64_ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def b64_stego_extract(text):
    """
    base64 隐写提取。
    原理：base64 每 4 个字符解出 3 字节；末尾填充 '=' 时，最后一个字符的低位是"没用到的位"，
    隐写就是把这些没用到的位拿来藏信息。

    对每一行：去掉 '='，取最后有效字符，把它的 6 位值里"未被使用"的低位取出来拼。
    """
    bits = ""
    for line in text.splitlines():
        line = line.strip()
        if not line or line not in "".join(chr(0) for _ in [0]) and len(line) < 4:
            continue
        # 只处理像 base64 的行
        if not all(c in B64_ALPHA or c == "=" for c in line):
            continue
        eq = line.count("=")
        if eq == 0:
            continue
        # 去掉尾部 '=' 后的最后一个字符
        last = line[: len(line) - eq][-1]
        val = B64_ALPHA.index(last)
        if eq == 1:      # 有 1 个 '='，最后字符只用高 4 位，低 2 位可藏
            bits += format(val & 0b11, "02b")
        elif eq == 2:    # 有 2 个 '='，最后字符只用高 2 位，低 4 位可藏
            bits += format(val & 0b1111, "04b")

    # 8 位一组转字符
    out = ""
    for i in range(0, len(bits) - 7, 8):
        out += chr(int(bits[i:i + 8], 2))
    return out


# ============================================================
# 4. 自定义码表 base64
# ============================================================
def b64_custom_decode(s, table):
    """
    用自定义码表解 base64。
    s     : 密文（可能带 '='）
    table : 64 个字符的码表字符串；题目给什么就填什么
    """
    std = B64_ALPHA
    trans = str.maketrans(table, std)
    return base64.b64decode(s.translate(trans)).decode("utf-8", "replace")


def b64_table_recover(plain, cipher):
    """
    已知明文头（如 'flag{'）时，反推自定义码表。
    plain  : 已知的明文开头，例如 'flag{'
    cipher : 对应的密文开头
    返回   : 对照关系列表
    """
    std_idx = [B64_ALPHA.index(c) for c in base64.b64encode(plain.encode()).decode() if c in B64_ALPHA]
    return list(zip(cipher, [std[i] for i in std_idx if i < len(std)]))


# ============================================================
# 5. ZIP 伪加密
# ============================================================
def zip_fix_fake_encrypt(src, dst):
    """
    修复 ZIP 伪加密：把本地文件头的加密标志位和目录区的标志位都清零。
    原理：真加密会同时置位两处；伪加密只置了其中一处（通常只改目录区）。
    做法：把 'PK\\x03\\x04' 后第 6、7 字节，以及 'PK\\x01\\x02' 后相应位置清 0。
    最省事的做法：两个标记后面紧跟的"通用标志位"（2 字节）全部改成 00 00。
    """
    data = bytearray(open(src, "rb").read())

    # 本地文件头 PK\x03\x04：flag 在偏移 +6，共 2 字节
    i = 0
    while True:
        i = data.find(b"PK\x03\x04", i)
        if i < 0:
            break
        data[i + 6] = 0
        data[i + 7] = 0
        i += 4

    # 中央目录 PK\x01\x02：flag 在偏移 +8，共 2 字节
    i = 0
    while True:
        i = data.find(b"PK\x01\x02", i)
        if i < 0:
            break
        data[i + 8] = 0
        data[i + 9] = 0
        i += 4

    open(dst, "wb").write(data)
    return dst


def zip_bruteforce_4digit(path, member=None):
    """4 位数字密码爆破（0000~9999）"""
    for i in range(10000):
        pwd = f"{i:04d}".encode()
        try:
            with zipfile.ZipFile(path) as z:
                z.extractall(pwd=pwd)
            return f"{i:04d}"
        except Exception:
            continue
    return None


# ============================================================
# 6. 曼彻斯特编码（"传感器"那类）
# ============================================================
def manchester_decode(hexstr, unit_bit="10", unit_bit_zero="01"):
    """
    曼彻斯特解码。
    hexstr : 十六进制串，如 '5555555595555A65556AA696AA6666666955'
    unit_bit: 代表 1 的两位组合
    unit_bit_zero : 代表 0 的两位组合
    """
    raw = bin(int(hexstr, 16))[2:]
    # 去掉前导 0（因为 int 转换会丢掉），补齐到 4*len 位
    expect = len(hexstr) * 4
    raw = raw.zfill(expect)

    out = ""
    for i in range(0, len(raw) - 1, 2):
        pair = raw[i:i + 2]
        if pair == unit_bit:
            out += "1"
        elif pair == unit_bit_zero:
            out += "0"
        else:
            out += "?"

    # 每 8 位转字符
    res = ""
    for i in range(0, len(out) - 7, 8):
        chunk = out[i:i + 8]
        if "?" in chunk:
            res += "?"
        else:
            res += chr(int(chunk, 2))
    return out, res


# ============================================================
# 演示：直接跑这个文件，会用你的真实题目验证一遍
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("【演示 1】变异凯撒 —— 模块_3\\crypto\\变异凯撒")
    c = "afZ_r9VYfScOeO_UL^RWUc"
    for k0, t in caesar_score(caesar_variation(c, start=1, step=1, mode="add", limit=40)):
        if "flag" in t.lower() or "{" in t:
            print(f"  起始偏移 {k0}: {t}")

    print("=" * 60)
    print("【演示 2】栅栏密码 —— 模块_3\\crypto\\篱笆墙的影子")
    c2 = "felhaagv{ewtehtehfilnakgw}"
    for k, t in fence_bruteforce(c2)[:5]:
        print(f"  key={k}: {t}")

    print("=" * 60)
    print("【演示 3】曼彻斯特解码 —— 模块_3\\crypto\\传感器")
    c3 = "5555555595555A65556AA696AA6666666955"
    for a, b in [("10", "01"), ("01", "10")]:
        bits, txt = manchester_decode(c3, a, b)
        print(f"  1={a} 0={b}: {txt!r}")

    print("=" * 60)
    print("【演示 4】普通凯撒全扫（拿来做兜底）")
    for k, t in caesar_bruteforce("synt{grfg}")[:3]:
        print(f"  shift={k}: {t}")
