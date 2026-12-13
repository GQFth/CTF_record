# uncompyle6 version 3.9.3
# Python bytecode version base 3.6 (3379)
# Decompiled from: Python 3.13.12 (main, Feb  4 2026, 15:06:39) [GCC 15.2.0]
# Embedded file name: 1.py
# Compiled at: 2022-09-17 15:54:07
# Size of source mod 2**32: 1433 bytes


def init_S():
    global S
    for i in range(256):
        S.append(i)


def init_T():
    global Key
    global T
    Key = "abcdefg"
    keylen = len(Key)
    for i in range(256):
        tmp = Key[i % keylen]
        T.append(tmp)


def swap_S():
    j = 0
    for i in range(256):
        j = (j + S[i] + ord(T[i])) % 256
        tmp = S[i]
        S[i] = S[j]
        S[j] = tmp


def Get_KeyStream():
    global KeyStream
    global text
    txtlen = len(text)
    j, t = (0, 0)
    for i in range(txtlen):
        i = i % 256
        j = (j + S[i]) % 256
        tmp = S[i]
        S[i] = S[j]
        S[j] = tmp
        t = (S[i] + S[j]) % 256
        KeyStream.append(S[t])


def Get_code():
    res = []
    for i in range(len(text)):
        res.append(ord(text[i]) ^ KeyStream[i])

    return res


if __name__ == "__main__":
    T, S, Key = [], [], []
    PlainText, CryptoText, KeyStream = "", "", []
    text = input("please input you flag:\n")
    if not text:
        print("bad")
        exit()
    init_S()
    init_T()
    swap_S()
    Get_KeyStream()
    res = Get_code()
    print(res)
    for i, ele in enumerate(res):
        if not ele == [84, 91, 254, 48, 129, 210, 135, 132, 112, 234, 208, 15, 213, 
         39, 108, 253, 86, 118, 248][i]:
            print("bad")
            exit()

    print("good")
# global CryptoText ## Warning: Unused global
# global PlainText ## Warning: Unused global

# okay decompiling pyAndR.pyc