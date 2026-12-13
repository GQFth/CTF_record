import ida_bytes

start_ = 0x0001135
end_ = 0x000116B

for i in range(start_, end_):
    if ida_bytes.get_wide_byte(i) == 0xEB and ida_bytes.get_wide_byte(i+1) == 0xFF:
        ida_bytes.patch_byte(i, 0x90)
        print("Patched at: " + hex(i))

print("patch done")