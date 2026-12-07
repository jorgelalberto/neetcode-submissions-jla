from collections import defaultdict as dd
class Solution:

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_ltr_nums = dd(int)
        t_ltr_nums = dd(int)
        for s_ltr, t_ltr in zip(s,t):
            s_ltr_nums[s_ltr] += 1
            t_ltr_nums[t_ltr] += 1

        for s_ltr in s_ltr_nums:
            if t_ltr_nums[s_ltr] != s_ltr_nums[s_ltr]:
                return False

        return True