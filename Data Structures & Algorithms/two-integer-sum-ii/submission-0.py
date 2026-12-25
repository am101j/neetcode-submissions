class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 1
        right = len(numbers)

        while left < right:
            sum1 = numbers[left-1] + numbers[right-1]
            if (sum1) == target:
                return [left, right]
            elif sum1 < target:
                left += 1
            else:
                right -= 1
        
        