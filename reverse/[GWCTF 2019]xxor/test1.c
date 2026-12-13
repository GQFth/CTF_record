#include <stdio.h>
#include <string.h>

#define MAXN 25
#define MAXLEN 1000

char str[MAXN][MAXLEN];
int a[MAXN];
int len, n;          // 全局

int check(const char *s1, const char *s2) {
    int len1 = (int)strlen(s1);
    int len2 = (int)strlen(s2);
    int num = len1 < len2 ? len1 : len2;   // min
    int i, j;
    for (i = 1; i < num; i++) {
        int f = 1;
        for (j = 0; j < i; j++) {
            if (s1[len1 - i + j] != s2[j]) { f = 0; break; }
        }
        if (f) return i;
    }
    return 0;
}

void dfs(const char *st, int num) {
    int i;
    if (num > len) len = num;              // 更新全局
    for (i = 0; i < n; i++) {
        int m;
        if (a[i] >= 2) continue;
        m = check(st, str[i]);
        if (m > 0) {
            a[i]++;
            dfs(str[i], num + (int)strlen(str[i]) - m);
            a[i]--;
        }
    }
}

int main(void) {
    int i;
    char start[MAXLEN + 2];

    scanf("%d", &n);                       // 直接赋给全局 n
    for (i = 0; i <= n; i++)
        scanf("%s", str[i]);

    start[0] = ' ';
    strcpy(start + 1, str[n]);
    dfs(start, 1);
    printf("%d\n", len);
    return 0;
}