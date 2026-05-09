class Solution(object):
    def maxSubArray(self, nums):
        """
        Complejidad Temporal:
        O(n)
        - recorre el arreglo una sola vez.

        Complejidad Espacial:
        O(1)
        - Solo se usa variables auxiliares.
        """

        actual = nums[0]
        mejor = nums[0]

        for i in range(1, len(nums)):
            actual = max(nums[i], actual + nums[i])
            mejor = max(mejor, actual)

        return mejor