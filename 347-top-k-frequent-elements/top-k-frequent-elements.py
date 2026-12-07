class Solution(object):
    def topKFrequent(self, nums, k):
        
        bucket = [[] for _ in range(len(nums) + 1)]
        s = {}

        for i in nums:
            if i in s:
                s[i] += 1
            else:
                s[i] = 1
            
        for num, freq in s.items():
            bucket[freq].append(num)

        res = [     ]
        for f in range(len(bucket)-1, 0, -1):
            if k == 0:
                break
            if bucket[f]:
                for j in bucket[f]:
                    if k == 0:
                        break
                    res.append(j)
                    k-=1

        return res

            
