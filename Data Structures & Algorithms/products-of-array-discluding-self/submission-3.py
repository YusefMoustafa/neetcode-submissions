class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        # instead of using extra space to build the prefix and postix arrays, we can run through the input array twice to calculate the prefix(first pass) where we fill res[i] with the product of elements before i. and the postfix(second pass) where we fill after i. 

        res = [1] * len(nums)
        prefix = 1

        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i] 

        postfix = 1

        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res