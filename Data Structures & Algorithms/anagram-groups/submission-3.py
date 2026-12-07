from collections import defaultdict as dd

class Solution:
    # {ltr: count}
    def getAnagram(self, ltrs: str) -> tuple[str]:
        anagram = [0]*26
        for ltr in ltrs:
            anagram[ord(ltr)-ord('a')] += 1 
        return tuple(anagram)

    # {anagram: strs}
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = dd(list)
        for ltrs in strs:
            anagrams[self.getAnagram(ltrs)].append(ltrs)
        return [ltrs for anagram, ltrs in anagrams.items()]