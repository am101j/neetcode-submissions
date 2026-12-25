class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        before = [1]
        after = [1]

        for i in range(len(nums) - 1):
            before.append(before[-1] * nums[i])
        
        for i in range(len(nums) - 1, 0, -1):
            after.append(after[-1] * nums[i])
        after.reverse()
        res = []
        
        for x,y in zip(before,after):
            res.append(x * y)
        
        return res
    

        


        