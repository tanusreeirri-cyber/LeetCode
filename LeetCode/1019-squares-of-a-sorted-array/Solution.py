class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l=[]
        for i in nums:
            square=i*i
            l.append(square)
        b=sorted(l)
        return b