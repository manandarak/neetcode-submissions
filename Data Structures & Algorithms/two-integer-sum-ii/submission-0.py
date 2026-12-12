class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        result = []
        p1 = 0
        p2 = len(numbers)-1
        while p1 <= p2:
            total = numbers[p1] + numbers[p2]
            if total > target:
                p2 = p2-1
            elif total < target:
                p1 = p1+1
            else :
                result.append(p1+1)
                result.append(p2+1)
                break
        return result
        