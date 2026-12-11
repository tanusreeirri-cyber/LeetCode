class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        for ch in ("qwertyuiopasdfghjklzxcvbnm"):
            if ch not in sentence:
                return False
        return True
        