class Solution(object):
    def groupAnagrams(self, strs):
        d = {}

        for s in strs:
            ss = str(sorted(s))
            if ss in d:
                d[ss].append(s)
            else:
                d[ss] = [s]
        
        res = []

        for l in d:
            res.append(d[l])
        
        return res