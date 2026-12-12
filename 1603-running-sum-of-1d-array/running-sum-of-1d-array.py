class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        l=[]
        prev=0
        for i in nums:
            prev+=i
            l.append(prev)
        return l
