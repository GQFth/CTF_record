#include<stdio.h>
#include<limits.h>
int minimumSumSubarray(int* nums, int numsSize, int l, int r) {
    int i, j, s, ans = INT_MAX, end;
    for (i = 0; i <= numsSize - l; i++)
    {
    	s = 0, end = i + r < numsSize ? i + r : numsSize;
    	for (j = i; j < end; j++)
    	{
    		s += nums[j];
    		if (s > 0 && j - i + 1 >= l && s < ans)
    			ans = s;
    	}
    }
    return ans == INT_MAX ? -1 : ans;
}


int main()
{
	int nums[] = {3, -2, 1, 4};
	int numsSize = 4;
	int l = 2;
	int r = 3;
	printf("%d\n", minimumSumSubarray(nums, numsSize, l, r));
	return 0;
}