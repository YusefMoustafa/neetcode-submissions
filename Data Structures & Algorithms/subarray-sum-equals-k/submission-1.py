class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # calculating the prefix sum of nums will allow us to see that if we do prefix[num] - k, we then know what needs to get chopped from the subarray (only when weve seen that amount before, so we see if its in the hashmap) to get us to a subarray of k.
        # we add prefixes one by one as we go through the input array once. 

        res = 0
        prefixSum = {0: 1}
        runningSum = 0

        # iterate over nums and add each num to the running sum.   
        # calc the diff = runningSum - k 
        # check and see if the diff is in the prefixSum hashmap. if so append its value to res. 
        # increment prefixSum[runningSum] by 1.
        # use .get(runningSum, 0) to avoid raising key error. .get(key, default val)

        for num in nums:
            runningSum += num
            diff = runningSum - k
            res += prefixSum.get(diff, 0)
            prefixSum[runningSum] = prefixSum.get(runningSum, 0) + 1
        return res

        