#include <stdio.h>

int main() {
	char b[] = "d`vxbQd";

	int i;
	for (i = 0; b[i] != '\0'; i++) {
		b[i] ^= 2;
		b[i] --;
	}
	printf("%s", b);

	return 0;
}
