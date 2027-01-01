class Solution:
    def maxSubarraySum(self, arr: list[int]) -> int:
        # Code here
        currSum = arr[0]
        maxSum = arr[0]

        for num in range (1, len(arr)):
            currSum = max(arr[num], currSum+arr[num])
            maxSum = max(maxSum, currSum)

        return maxSum 