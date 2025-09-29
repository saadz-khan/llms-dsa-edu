class Solution(object):
    def checkEqualPartitions(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: bool
        """
        total = 1
        for num in nums:
            total *= num
        if total != target * target:
            return False
        
        nums.sort()
        s = set()
        for num in nums:
            if num == target:
                return True
            new_set = set(s)
            if num < target:
                new_set.add(num)
            for p in s:
                new_prod = p * num
                if new_prod == target:
                    return True
                if new_prod < target:
                    new_set.add(new_prod)
            s = new_set
        return False
