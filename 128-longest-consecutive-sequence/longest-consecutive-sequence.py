class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s=set(nums)
        c=0
        for i in s:
            if i-1 not in s:
                length=1
                while i+length in s:
                    length=length+1
                c=max(c,length)
        return c

        