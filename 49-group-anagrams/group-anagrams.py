class Solution(object):
    def groupAnagrams(self, strs):
        d = {}

        for s in strs:
            if str(sorted(s)) in d:
                d[str(sorted(s))].append(s)
            else:
                d[str(sorted(s))] = [s]
        
        res = []

        for l in d:
            res.append(d[l])
        
        return res