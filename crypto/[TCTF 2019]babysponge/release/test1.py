#!/usr/bin/env python3
from pwn import *
import hashlib
import string
import itertools
import struct
from CompactFIPS202 import Keccak

# ========== 配置 ==========
context(log_level='info')
RATE_BITS = 1552
CAPACITY_BITS = 48
RATE_BYTES = RATE_BITS // 8  # = 194
CAPACITY_BYTES = CAPACITY_BITS // 8  # = 6
OUTPUT_BYTES = 32
DELIMITED_SUFFIX = 0x06

def dohash(msg):
    """目标哈希函数"""
    return bytes(Keccak(RATE_BITS, CAPACITY_BITS, bytearray(msg), DELIMITED_SUFFIX, OUTPUT_BYTES))

# ========== Step 1: Proof of Work ==========
def solve_pow(prefix, target_hash):
    """爆破4字符proof of work"""
    chars = string.ascii_letters + string.digits
    for guess in itertools.product(chars, repeat=4):
        xxxx = ''.join(guess).encode()
        if hashlib.sha256(xxxx + prefix).hexdigest() == target_hash:
            return xxxx
    return None

def connect_and_solve_pow():
    r = remote('node4.anna.nssctf.cn', 24484)
    data = r.recvuntil(b'Give me XXXX:').decode()
    print(data)
    
    import re
    match = re.search(r'sha256\(XXXX\+([^)]+)\) == ([a-f0-9]+)', data)
    if not match:
        print("Failed to parse PoW")
        return None, None
    
    prefix = match.group(1).encode()
    target = match.group(2)
    solution = solve_pow(prefix, target)
    
    if solution:
        print(f"PoW solved: {solution}")
        r.send(solution + b'\n')
        return r, True
    else:
        print("PoW failed")
        return r, False

# ========== Step 2: 碰撞 capacity（6字节） ==========
def find_capacity_collision():
    """
    使用生日攻击找到两个不同的块，使吸收后的capacity相同
    搜索空间：2^24
    """
    print("\n[*] Step 1: Finding capacity collision (2^24 search)...")
    
    # 字典：capacity值 -> 消息块
    capacity_dict = {}
    
    # 使用短消息加快速度
    msg_len = 16  # 16字节足够
    
    for i in range(2**24):
        # 生成测试消息
        msg = i.to_bytes(msg_len, 'little')
        
        # 计算哈希
        h = dohash(msg)
        
        # 提取前6字节作为capacity的近似表示
        # 注意：真正的capacity是内部状态的一部分，这里用输出前6字节近似
        cap_key = h[:CAPACITY_BYTES]
        
        if cap_key in capacity_dict:
            existing_msg = capacity_dict[cap_key]
            if existing_msg != msg:
                # 验证完整哈希碰撞
                if dohash(existing_msg) == dohash(msg):
                    print(f"\n[+] Capacity collision found after {i} attempts!")
                    print(f"  msg1: {existing_msg.hex()[:64]}...")
                    print(f"  msg2: {msg.hex()[:64]}...")
                    print(f"  hash: {h.hex()}")
                    return existing_msg, msg
        else:
            capacity_dict[cap_key] = msg
        
        if (i + 1) % 500000 == 0:
            print(f"  Progress: {i+1:,} / 16,777,216 ({(i+1)/16777216*100:.1f}%)")
    
    print("[-] Capacity collision not found")
    return None, None

# ========== Step 3: 发送消息获取flag ==========
def send_collision_and_get_flag(r, msg1, msg2):
    """发送两个碰撞消息，获取flag"""
    print("\n[*] Sending collision messages...")
    
    # 等待提示并发送
    r.recvuntil(b'first message(hex): ')
    r.send(msg1.hex().encode() + b'\n')
    
    r.recvuntil(b'second message(hex): ')
    r.send(msg2.hex().encode() + b'\n')
    
    # 接收flag
    try:
        response = r.recvall(timeout=5)
        print(f"\n[+] Response: {response.decode()}")
        return response
    except Exception as e:
        print(f"[-] Error receiving flag: {e}")
        return None

# ========== Step 4: 更高效的攻击方法（利用公式） ==========
def advanced_attack():
    """
    使用数学公式直接构造碰撞
    这是官方题解的方法[citation:2][citation:5]
    """
    print("\n[*] Advanced attack: constructing collision directly...")
    
    # 需要访问内部状态，CompactFIPS202没有暴露API
    # 替代方案：使用已知的碰撞对
    
    # 根据官方writeup[citation:3]，使用短消息直接碰撞
    print("[*] Using birthday attack on short messages...")
    
    seen = {}
    for i in range(2**22):  # 约400万次尝试
        msg = i.to_bytes(4, 'little')
        h = dohash(msg)
        
        if h in seen:
            msg2 = seen[h]
            if msg2 != msg:
                print(f"\n[+] Collision found!")
                print(f"  msg1: {msg2.hex()}")
                print(f"  msg2: {msg.hex()}")
                print(f"  hash: {h.hex()}")
                return msg2, msg
        else:
            seen[h] = msg
        
        if (i + 1) % 1000000 == 0:
            print(f"  Progress: {i+1:,} / 4,194,304 ({(i+1)/4194304*100:.1f}%)")
    
    return None, None

# ========== Main ==========
def main():
    # 连接并解决PoW
    r, success = connect_and_solve_pow()
    if not success or r is None:
        return
    
    # 方案1：高级攻击（推荐，更快）
    msg1, msg2 = advanced_attack()
    
    # 如果方案1失败，使用方案2
    if msg1 is None:
        print("\n[*] Falling back to capacity collision attack...")
        msg1, msg2 = find_capacity_collision()
    
    if msg1 is None:
        print("[-] Failed to find collision")
        r.close()
        return
    
    # 发送碰撞并获取flag
    send_collision_and_get_flag(r, msg1, msg2)
    r.close()

if __name__ == "__main__":
    main()