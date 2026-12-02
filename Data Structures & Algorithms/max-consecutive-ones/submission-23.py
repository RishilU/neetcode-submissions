class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        currentCount = 0
        bestCount = 0
        for eachNumber in nums:
            if eachNumber == 1:
                currentCount += 1
            else:
                if currentCount > bestCount:
                    bestCount = currentCount
                currentCount = 0

        if currentCount > bestCount:
            bestCount = currentCount
        return bestCount