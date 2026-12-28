# Last updated: 12/28/2026, 1:56:59 PM
1class Solution(object):
2    def merge(self, nums1, m, nums2, n):
3        for i in range(n):
4            nums1[m + i] = nums2[i]
5
6        nums1.sort()