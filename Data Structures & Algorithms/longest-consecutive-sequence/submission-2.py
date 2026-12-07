class Solution:
    #this passes TLE
    def longestConsecutive(self, nums: list[int]) -> int:
        hm = set(nums)
        count = 0

        for num in hm:
            if num-1 not in hm:
                currCount = 0
                while num+currCount in hm:
                    currCount+=1
                count = max(currCount, count)
        return count
        