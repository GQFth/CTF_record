#include<stdio.h>
int main()
{
	int a[10], i, mx, mx_i, mi, mi_i, t;
	for (i = 0; i < 10; i++)
		scanf("%d", &a[i]);
		
	mx = mi = a[0];
	for (i = 1; i < 10; i++)
	{
		if (mx < a[i]) 
		{
			mx_i = i;
			mx = a[i];
		}
		if (mi > a[i]) 
		{
			mi_i = i;
			mi = a[i];
		}
	}
	
	t = a[0], a[0] = a[mx_i], a[mx_i] = t;
	t = a[9], a[9] = a[mi_i], a[mi_i] = t;
	
	for (i = 0; i < 10; i++)
		printf("%d ", a[i]);
	return 0;
}
