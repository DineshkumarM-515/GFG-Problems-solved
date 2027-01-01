class Solution:
    def majorityElement(self, arr: list[int]) -> int:
        # code here
        freq = {}
        for num in arr:
            freq[num] = freq.get(num,0)+1

        n = len(arr)
        for key, val in freq.items():
            if val > n/2:
                return key

        return -1