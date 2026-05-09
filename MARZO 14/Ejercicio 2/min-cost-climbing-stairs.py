class Solution(object):
    def minCostClimbingStairs(self, cost):
        """
        :type cost: List[int]
        :rtype: int

        Subproblema: dp[i] = costo mínimo para llegar al escalón i
        Recurrencia: dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])
          - Llegar desde un escalón atrás: dp[i-1] + cost[i-1]
          - Llegar desde dos escalones atrás: dp[i-2] + cost[i-2]
        Casos base: dp[0] = 0, dp[1] = 0 (podemos empezar en índice 0 o 1 sin costo)
        La meta es llegar al escalón n (más allá del último índice)
        Complejidad: O(n) tiempo, O(1) espacio
        """
        previo_dos, previo_uno = 0, 0

        for indice in range(2, len(cost) + 1):
            minimo_actual = min(
                previo_uno + cost[indice - 1],
                previo_dos + cost[indice - 2]
            )

            previo_dos, previo_uno = previo_uno, minimo_actual

        return previo_uno