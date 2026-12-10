class Solution(object):
    def topKFrequent(self, nums, k):
        bucket = [[] for _ in range(len(nums)+1)]
        d = {}

        for n in nums:
            if n in d:
                d[n] += 1
            else:
                d[n] = 1
            
        for key, value in d.items():
            bucket[value].append(key)

        res = []

        for n in range(len(bucket)-1, 0, -1):
            for num in bucket[n]:
                res.append(num)
                k-=1
                if k == 0:
                    break
            if k == 0:
                break
        return res

        
        


            
