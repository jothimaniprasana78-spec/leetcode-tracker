# Last updated: 12/28/2026, 12:07:18 PM
1class Solution(object):
2    def arraySign(self, nums):
3        ans = 1
4        for i in nums:
5            ans=ans*i
6        return self.signFunc(ans)
7    def signFunc(self,ans):
8        if(ans>0):
9            return 1
10        elif(ans<0):
11            return -1
12        else:
13            return 0
14        