import math
import sys

# 增加限制，2020! 大约有 5800 多位数字
sys.set_int_max_str_digits(10000)

# part1:2020!
part1 = hex(eval(str(math.factorial(2020))[:8]))[2:]
# part2
part2 = hex(eval(str(pow(520,1314) + pow(2333,666))[:8]))[2:]
# part3:x=−80538738812075974,y=80435758145817515,z=12602123297335631
part3 = hex(eval(str(abs(-80538738812075974) + abs(80435758145817515) + abs(12602123297335631))[:8]))[2:]
# part4
part4 = hex((pow(22,2) + 36) * 1314)
print(f'{part1}-{part2}-{part3}-{part4[2:]}')