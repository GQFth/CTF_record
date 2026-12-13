v3 = 2147122737
v4 = [140540, -2008399303, 141956, 139457077, 262023,
      -2008923597, 143749, 2118271985, 143868]

u32 = lambda x: x & 0xFFFFFFFF      # 把负数当成 32 位无符号

rows = []
for i in range(5):
    lo = u32(v3) if i == 0 else u32(v4[2*i - 1])   # ← i=0 时读 v3
    v6 = (u32(v4[2*i]) << 32) | lo                  # 高 32 位 | 低 32 位

    # 取 bit49..bit0（等价于 C 里先存 LSB 再倒序打印）
    bits = [(v6 >> k) & 1 for k in range(50)]
    rows.append("".join("*" if b else " " for b in reversed(bits)))

for r in rows:
    print(r)

print("\n--- 按 5 列切块 ---")
for k in range(0, 50, 5):
    print("  " + "   ".join(r[k:k+5].replace(" ", ".") for r in rows))