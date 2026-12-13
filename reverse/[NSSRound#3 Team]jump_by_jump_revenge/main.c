// // positive sp value has been detected, the output may be wrong!
// int __usercall sub_4118DA@<eax>(unsigned __int16 a1@<dx>, int a2@<ebp>)
// {
// LABEL_1:
//   __indword(a1);
//   while ( 1 )
//   {
//     // 我们拿到文件发现 显示得到了 a1 得知 然后将这个a2 + a2 - 64 - 40
//     // 我们进行转换 然后计算
//     a1 = (*(char *)(a2 + *(_DWORD *)(a2 - 64) - 40)
//         + *(char *)(a2 + (*(_DWORD *)(a2 - 64) * *(_DWORD *)(a2 - 64) + 123) % 21 - 40))
//        % 96
//        + 32;
//     *(_BYTE *)(a2 + (*(_DWORD *)(a2 - 64))++ - 40) = a1;
//     if ( *(int *)(a2 - 64) >= 29 )
//       break;
//     if ( *(_DWORD *)(a2 - 64) == 29 )
//       goto LABEL_1;
//   }
//   if ( !j_strcmp((const char *)(a2 - 40), *(const char **)(a2 - 52)) )
//     puts("right!");
//   else
//     puts("nope!");
//   return 0;
// }


while (1) {
    int k = (i * i + 123) % 21;
    char c = (buf[i] + buf[k]) % 96 + 32;
    buf[i] = c;
    i++;
    if (i >= 29) break;
}