class Solution:
    def findMajority(self, nums):
        # code here
        elems = []
        freq = {}

        for num in nums:
            freq[num] = freq.get(num,0)+1

        for key, value in freq.items():
            if value > len(nums) / 3:
                elems.append(key)

        return sorted(elems)