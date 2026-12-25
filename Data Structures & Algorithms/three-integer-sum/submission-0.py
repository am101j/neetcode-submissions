class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        #[-4, -1, -1, 0, 1, 2]

        final = []
        nums.sort()
        for i in range(len(nums)-2):
            if (i > 0 and nums[i] == nums[i-1]):
                continue
            target = -1 * nums[i]

            left = i + 1
            right = len(nums) - 1

            while left < right:
                sum1 = nums[left] + nums[right]
                if sum1 == target:
                    final.append([nums[i], nums[left], nums[right]])
                    left += 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                
                if sum1 < target:
                    left += 1
                else:
                    right -= 1
        
        return final 



        