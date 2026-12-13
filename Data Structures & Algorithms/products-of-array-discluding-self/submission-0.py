class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #we will default these to be 1s
        res = [1] * (len(nums))

        #in the first pass we will calculate the prefixes and append to the res
        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        
        #then in the second pass we will calculate the post and multiply that into the res
        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        
        return res
