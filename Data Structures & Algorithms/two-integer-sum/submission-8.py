class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}
        for i in range(len(nums)):
            if target - nums[i] not in store.keys():
                store[nums[i]] = i
            else:
                return [store[target-nums[i]], i]