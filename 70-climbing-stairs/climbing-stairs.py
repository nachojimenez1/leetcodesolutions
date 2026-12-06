class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        f = 1
        s = 2
        if n == 1:
            return 1
        elif n == 2:
            return 2
        else:
            for i in range(2,n):
                aux = s
                s = s + f
                f = aux

        return s