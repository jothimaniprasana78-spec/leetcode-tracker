# Last updated: 12/28/2026, 1:46:04 PM
1class Solution(object):
2    def maxProduct(self, nums):
3        nums.sort()
4
5        a = nums[-1]
6        b = nums[-2]
7
8        return (a - 1) * (b - 1)
9      
10        