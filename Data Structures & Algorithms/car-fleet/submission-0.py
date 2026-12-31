class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed))
        cars.sort(reverse=True)

        # We start from the postiion closest to target and then keep track of the number of fleets

        num_fleets = 1
        last_reach_time = (target - cars[0][0]) / cars[0][1]

        for i in range(1, len(cars), 1):
            curr_reach_time = (target - cars[i][0]) / cars[i][1]
            if curr_reach_time > last_reach_time: # we create a new fleet
                last_reach_time = curr_reach_time
                num_fleets += 1
        

        return num_fleets
            