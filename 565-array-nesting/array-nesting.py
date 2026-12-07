class Solution(object):
    def arrayNesting(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        self.numss = nums
        maxval = -1
        self.vistos = set()

        for i in range(len(nums)):
            self.vistos.add(i)
            val = 1 + self.buscar(i)
            if val > maxval:
                maxval = val
        
        return maxval


    def buscar(self,n):
        indice = self.numss[n]
        if indice in self.vistos:
            return 0
        self.vistos.add(indice)
        return 1 + self.buscar(indice)

        