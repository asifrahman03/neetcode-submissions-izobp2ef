class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet_time = -1
        res = 0

        new_arr = []
        # Build new array as pairings
        for i in range(len(position)):
            new_arr.append((position[i], speed[i]))
        
        # Now sort descending
        new_arr.sort(reverse=True)
        for pos, time in new_arr:
            arrival = (target - pos) / time
            if arrival > fleet_time:
                fleet_time = arrival
                res += 1
        return res

        