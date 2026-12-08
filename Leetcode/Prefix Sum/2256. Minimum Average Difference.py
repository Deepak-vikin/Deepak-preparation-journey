"""
You are given a 0-indexed integer array nums of length n.

The average difference of the index i is the absolute difference between the average of the first i + 1 elements of nums and the average of the last n - i - 1 elements. Both averages should be rounded down to the nearest integer.

Return the index with the minimum average difference. If there are multiple such indices, return the smallest one.

Note:

The absolute difference of two numbers is the absolute value of their difference.
The average of n elements is the sum of the n elements divided (integer division) by n.
The average of 0 elements is considered to be 0.


Example 1:

Input: nums = [2,5,3,9,5,3]
Output: 3
Explanation:
- The average difference of index 0 is: |2 / 1 - (5 + 3 + 9 + 5 + 3) / 5| = |2 / 1 - 25 / 5| = |2 - 5| = 3.
- The average difference of index 1 is: |(2 + 5) / 2 - (3 + 9 + 5 + 3) / 4| = |7 / 2 - 20 / 4| = |3 - 5| = 2.
- The average difference of index 2 is: |(2 + 5 + 3) / 3 - (9 + 5 + 3) / 3| = |10 / 3 - 17 / 3| = |3 - 5| = 2.
- The average difference of index 3 is: |(2 + 5 + 3 + 9) / 4 - (5 + 3) / 2| = |19 / 4 - 8 / 2| = |4 - 4| = 0.
- The average difference of index 4 is: |(2 + 5 + 3 + 9 + 5) / 5 - 3 / 1| = |24 / 5 - 3 / 1| = |4 - 3| = 1.
- The average difference of index 5 is: |(2 + 5 + 3 + 9 + 5 + 3) / 6 - 0| = |27 / 6 - 0| = |4 - 0| = 4.
The average difference of index 3 is the minimum average difference so return 3.
"""
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        pref=[0]*len(nums)
        suff=[0]*len(nums)
        pref[0]=nums[0]
        suff[-1]=nums[-1]
        for i in range(1,len(nums)):
            pref[i]=nums[i]+pref[i-1]
            suff[n-i-1]=suff[n-i]+nums[n-i-1]
        ans=float("inf")
        ans_idx=0
        for i in range(n):
            a=pref[i]//(i+1)
            b=(suff[i+1]//(n-i-1)) if i+1<n else 0
            if abs(a-b) < ans:
                ans=abs(a-b)
                ans_idx=i
        return ans_idx
obj=Solution()
res=obj.minimumAverageDifference([2,5,3,9,5,3])
print(res)