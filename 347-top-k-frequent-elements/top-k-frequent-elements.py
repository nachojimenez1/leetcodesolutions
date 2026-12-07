class Solution(object):
    def topKFrequent(self, nums, k):
        
        s = {}

        for i in nums:
            if i in s:
                s[i] += 1
            else:
                s[i] = 1

        res = []

        for _ in range(k):
            max_key = max(s, key=s.get)
            res.append(max_key)
            s[max_key] = -1
        
        return res
