import base64

# Base92 解码
def b92(s):
    n = 0
    for c in s: 
        n = n * 92 + b'!"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~'.index(c)
    return bytes([(n >> (8*i)) & 0xFF for i in range((n.bit_length()+7)//8-1, -1, -1)])

# 所有解码器
decoders = {
    'b16': base64.b16decode,
    'b32': base64.b32decode,
    'b64': base64.b64decode,
    'b85': base64.b85decode,
    'b92': b92
}

c = b";DCd3<^h+*=);&2<)cIY;D9t$<`N[.9e]IA<E;^p;DCUd;FX,N=):c*:.B1k<)keK<blMT=):c&<,?MR;DD?D;FN<8;f#u:<)cUm;D9h6<E3R2;FOJY<)uUk;DCUd<^gOp<GYi0<bkT%;D9h6<^gP&9l*j*<*!s=;D9eM<^h+/<GYQ(<`X0><E1nM;D;WV9e]I9<)uUm;c[^C<^fbY=):>s<*!g(<&%!3:f0A="

# 暴力枚举单个解码步骤
def brute_one_step(data):
    for name, dec in decoders.items():
        try:
            result = dec(data)
            # 解码后是可打印字符就尝试
            if result and all(32 <= b < 127 or b in (9,10,13) for b in result):
                print(f"  {name} -> {result[:50]}...")
                return result
        except:
            pass
    return None

# 递归暴力枚举所有路径
def brute_all(data, depth=0):
    print("  "*depth + f"尝试解码: {data[:30]}...")
    
    for name, dec in decoders.items():
        try:
            result = dec(data)
            # 检查是否有效（可打印或看起来像编码）
            if result and len(result) > 0:
                # 判断是否可能是最终flag
                if b'flag' in result.lower() or b'NSSCTF' in result:
                    print(f"\n🎉 找到flag! {name} -> {result.decode()}")
                    return True
                
                # 递归继续
                print("  "*depth + f"  {name} 成功, 继续...")
                if brute_all(result, depth+1):
                    return True
        except:
            pass
    return False

print("开始暴力枚举所有解码路径...")
brute_all(c)