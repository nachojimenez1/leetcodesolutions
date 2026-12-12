class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        
        l = 0
        r = len(nums)-1

        while(l < r):
            mid = (l + r) // 2
    
            if nums[mid] < nums[r]:
                r = mid
            else:
                l = mid + 1

        pivote = l
        n = len(nums)
        l, r = 0, n-1

        while(l <= r):
            
            mid = (l+r) // 2
            real = (mid + pivote) % n

            if nums[real] == target:
                return real
            elif nums[real] < target:
                l = mid + 1
            else:
                r = mid - 1
            
        return -1