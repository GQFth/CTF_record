int main()
{
    char Str2[1] = "a";

    strcpy(Str2, "{34sy_r3v3rs3}");
    printf_0("please put your flag:");
    scanf("%s", Str1);
    for ( i = 0; i <= 665; ++i )
    {
        if ( Str1[i] == 101 )
        Str1[i] = 51;
    }
    for ( i = 0; i <= 665; ++i )
    {
        if ( Str1[i] == 97 )
        Str1[i] = 52;
    }
    if ( strcmp(Str1, Str2) )
        printf_0("you are wrong,see again!");
    else
        printf_0("you are right!");
    system_0("pause");
    return 0;
}