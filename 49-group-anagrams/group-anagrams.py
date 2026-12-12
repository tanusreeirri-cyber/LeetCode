class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        l={}
        for i in strs:
            key=''.join(sorted(i))
            l.setdefault(key,[]).append(i)
        return list(l.values())

        