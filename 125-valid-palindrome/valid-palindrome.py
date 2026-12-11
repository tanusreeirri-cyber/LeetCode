class Solution:
    def isPalindrome(self, s: str) -> bool:
        c=[ch for ch in s.lower() if ch.isalnum()]
        return(c==c[::-1])
        