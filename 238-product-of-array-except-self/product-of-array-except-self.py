class Solution(object):
    def productExceptSelf(self, nums):
        n = len(nums)
        izq = [1] * n   # izq[i] = producto de lo que hay a la izquierda de i
        dcha = [1] * n  # dcha[i] = producto de lo que hay a la derecha de i

        for i in range(1, n):
            izq[i] = izq[i - 1] * nums[i - 1]

        for i in range(n - 2, -1, -1):
            dcha[i] = dcha[i + 1] * nums[i + 1]

        return [a * b for a, b in zip(izq, dcha)]