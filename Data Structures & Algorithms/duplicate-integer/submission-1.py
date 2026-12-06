class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # It need to check if the a character appears more than once, if it does it will return true
        Map = set()

        for i in nums:
            if i in Map:
                return True
            Map.add(i)
        return False


