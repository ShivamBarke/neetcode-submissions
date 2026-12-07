class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hm = set()
        count = 1

        if len(nums)<2:
            return len(nums)
        for i in nums:
            hm.add(i)

        for num in nums:
            if num-1 not in hm:
                currCount = 1
                seqStart = num
                while seqStart+1 in hm:
                    currCount+=1
                    seqStart = seqStart+1
                count = max(currCount, count)


        return count


