class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        before = [1]
        after = [1]
        for i in range(0, len(nums) - 1):
            before.append(before[-1] * nums[i])
        for i in range(len(nums) - 1, 0, -1):
            after.append(after[-1] * nums[i])
        after.reverse()
        
        final = []
        for x,y in zip(before, after):
            final.append(x * y)

        return final


        


        