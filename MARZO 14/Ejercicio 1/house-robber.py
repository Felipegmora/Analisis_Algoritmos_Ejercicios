class Solution(object):
    def rob(self, nums):
        """
        Subproblema: dp[i] = máximo beneficio considerando las casas 0..i
        Recurrencia: dp[i] = max(dp[i-1], nums[i] + dp[i-2])
          - No robar casa i: dp[i-1]
          - Robar casa i: nums[i] + dp[i-2] (no podemos robar la adyacente)
        Casos base: dp[0] = nums[0], dp[1] = max(nums[0], nums[1])
        Optimización de espacio: solo necesitamos los dos valores anteriores
        Complejidad: O(n) tiempo, O(1) espacio
        """
        sin_actual, con_actual = 0, 0
        for dinero in nums:
            sin_actual, con_actual = con_actual, max(con_actual,    
            dinero + sin_actual)
        return con_actual