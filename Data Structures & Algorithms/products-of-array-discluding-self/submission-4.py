class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        

        # given an int arr nums
        # we want to return an array where the ith element is the product of all elements except i.
        # create prefix and postfix arr so that way we can have the product of all eleements up to ith element not including it. 
        # then final_arr[i] = prefix[i] * postfix[i]

        # prefix = [1] * len(nums)
        # product = 1 (default val)
        # iterate over len(nums) from left to right for prefix
            # prefix[i] = product
            # product *= nums[i]
        # same for postfix but were going to iterate from right to left and reset product to 1.
        # res = [1] * len(nums)
        # for i in range(len(pre))
            # res[i] = pre[i] * post[i]

        prefix = [1] * len(nums)
        product = 1
        for i in range(len(nums)):
            prefix[i] = product
            product *= nums[i]
        
        postfix = [1] * len(nums)
        product = 1
        for i in range(len(nums)-1, -1, -1):
            postfix[i] = product
            product *= nums[i]
        
        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = postfix[i] * prefix[i]
        return res