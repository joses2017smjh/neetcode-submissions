class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        plss = {}
        res = []
        for i in range(len(nums)):
            check = target - nums[i]
            if nums[i] in plss:
                res.append(plss[nums[i]])
                res.append(i)
                return res
            plss[check] = i
        return -1;     


