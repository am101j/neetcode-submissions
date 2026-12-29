class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            # mid in right chunk, target in left chunk 
            if nums[mid] <= nums[-1] and target > nums[-1]:
                right = mid - 1
            elif nums[mid] > nums[-1] and target <= nums[-1]:
                left = mid + 1
            else:
                if target < nums[mid]:
                    right = mid - 1
                elif target > nums[mid]:
                    left = mid + 1
                else:
                    return mid 
        return -1 