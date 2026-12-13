from random import randint
from Crypto.Util.number import *
import gmpy2


def solve():
    flag = "NSSCTF{lzw_uswksj_uahzwj_ak_gfw_gx_lzw_egkl_tskau_udskkausd_uahzwjk}"

    ans = randint(1, 100) % 26

    assert flag.startswith('NSSCTF{')
    assert all([ord(c) not in range(ord('A'),ord('Z')) for c in flag[7:-1]])

    for char in flag[7: -1]:
        if ord('a') <= ord(char) <= ord('z'):
            index = ord(char) - ord('a')
            new_char = chr((index + ans) % 26 + ord('a'))
            print(new_char, end='')
        else:
            print(char, end='')
    print('\n')

if __name__ == '__main__':
    for i in range(50):
        solve()