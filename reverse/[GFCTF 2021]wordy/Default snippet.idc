start_ = 0x0001135
end_ = 0x000116B
for i in range(start_, end_):
    if get_wide_byte(i) == 0xEB and get_wide_byte(i+1) == 0xFF:
        patch_byte(i, 0x90)
print("patch done")