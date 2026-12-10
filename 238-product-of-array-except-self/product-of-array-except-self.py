class Solution(object):
    def productExceptSelf(self, nums):
        l = [1 for _ in range(len(nums))]
        r = [1 for _ in range(len(nums))]
        l[0] = 1
        r[len(nums)-1] = 1

        for n in range(1,len(nums)):
            l[n] = l[n-1] * nums[n-1]

        for n in range(len(nums)-2,-1,-1):
            r[n] = r[n+1] * nums[n+1]
            
        res = []
        for left, right in zip(l,r):
            res.append(left*right)

        return res