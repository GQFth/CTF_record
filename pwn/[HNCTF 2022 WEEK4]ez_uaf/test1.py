# 打乱顺序的flag
code_lines = [
    "5: }",
    "1: f",
    "3: g",
    "2: l",
    "4: {",
    "6: l",
    "7: o",
    "8: g",
    "9: i",
    "10: c",
    "11: _",
    "12: k",
    "13: e",
    "14: y"
]

code_lines.sort(key=lambda str:int(str.split(':')[0]))
print(code_lines)
print(''.join([_.split(': ')[1] for _ in code_lines]))