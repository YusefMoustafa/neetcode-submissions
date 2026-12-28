class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        # simplify our solutions space by removing the pre and post arr and calculating on a single res arr. 
        # calc the prefix first on res.
        # keep track of product, set to 1. 
        # iterate over len nums. left to right. 
            # res[i] = product
            # product *= nums[i]
        # reset product to 1. 
        # iterate over len nums from right to left now. 
            # res[i] *= product . this allows us to multiply pre and postfix.
            # product *= nums[i]

        # return res

        res = [1] * len(nums)
        product = 1
        for i in range(len(nums)):
            res[i] = product
            product *= nums[i]
        product = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= product
            product *= nums[i]
        return res