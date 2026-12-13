#include <stdio.h>
int main() {
	int a, b, c;
	printf("µ±Ç°µÄ½øÖÆ£º\n");
	scanf("%d", &a);
	
	pinrtf("Òª×ª»»µÄÊý×Ö£º\n");
	if (a == 8) 
	{
		scanf("%o", &b);
	} else if (a == 10) 
	{
		scanf("%d", &b);
	} else if (a == 16) 
	{
		scanf("%x", &b);
	}
	
	printf("Òª×ª»»µÄ½øÖÆ£º\n"); 
	scanf("%d", &c);
	
	if (c == 8) 
	{
		printf("%#o\n", b);
	} else if (c == 10) 
	{
		printf("%#d\n", b);
	} else if (c == 16)
	{
		printf("%#x\n", b);
	}
	return 0;
}

