class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n=sorted(nums)
        y=max(n[0]*n[1]*100000,n[-1]*n[-2]*100000,n[0]*n[-1]*-100000)
        return y
        
        