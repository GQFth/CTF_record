#include <stdio.h>

int main() {
    char a1[] = "flag{WeLcome_to-SWPU}}";
    int a2 = 5;

    for (int i = 0; i < strlen(a1); ++i )
        {
        if ( a1[i] < 65 || a1[i] > 90 )
        {
            if ( a1[i] >= 97 && a1[i] <= 122 )
            a1[i] = (a2 + a1[i] - 97) % 26 + 97;
        }
        else
        {
            a1[i] = (a2 + a1[i] - 65) % 26 + 65;
        }
        }
    printf("%s/n", a1);
    return 0;
}