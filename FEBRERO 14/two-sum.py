class Solution(object):
    def twoSum(self, nums, target):
        """
        Devuelve los índices de los dos números en la lista dond la suma es igual al valor objetivo
        Complejidad O(n^2)
        """
        for i in range(len(nums)-1):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]