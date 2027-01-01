class Solution:
	def maxProduct(self, arr: list[int]) -> int:
		# code here
		currMin = arr[0]
		currMax = arr[0]
		globalMax = arr[0]
		
		for i in range(1, len(arr)):
		    tempMax = currMax
		    tempMin = currMin
		    
		    currMin = min(arr[i], tempMax * arr[i], tempMin * arr[i])
		    currMax = max(arr[i], tempMax * arr[i], tempMin * arr[i])
		    
		    globalMax = max(globalMax, currMax)
		   
		
		return globalMax