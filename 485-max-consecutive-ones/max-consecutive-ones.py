class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        res = 0
        cnt = 0

        for i in nums:
            if i == 0:
                cnt = 0
            elif i == 1:
                cnt += 1
            res = max(res, cnt)

        return max(res, cnt)
