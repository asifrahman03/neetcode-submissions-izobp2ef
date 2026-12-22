class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        res = 0
        low = 1
        high = max(piles)

        def checkSpeed(k: int):
            total_time = 0
            for val in piles:
                if total_time > h:
                    return False
                total_time += (val + k - 1) // k
            
            if total_time <= h:
                return True
            return False

        while low <= high:
            mid = (low + high) // 2

            if checkSpeed(mid):
                res = mid
                high = mid - 1
            else:
                low = mid + 1
        return res
        