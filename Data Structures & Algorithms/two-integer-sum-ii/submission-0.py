class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        output = []
        
        left = 0
        right = len(numbers) - 1

        while (left < right):
            total = numbers[left] + numbers[right]

            if total == target:
                output.append(left + 1)
                output.append(right + 1)
                return output

            elif total < target:
                left += 1
            
            elif total > target:
                right -= 1

        