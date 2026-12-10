from collections import defaultdict as dd
class Solution:

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_freq = dd(int)

        for num in nums:
            num_to_freq[num] += 1

        freq_to_num = [[] for _ in range(0, len(nums)+1)] 
        for num, freq in num_to_freq.items():
            freq_to_num[freq].append(num)

        i = len(nums)
        k_temp = 0
        ans = []
        while k_temp < k:
            if freq_to_num[i] == 0:
                i -= 1
                continue
            for num in freq_to_num[i]:
                ans.append(num)
                k_temp += 1
            i -= 1
        return ans