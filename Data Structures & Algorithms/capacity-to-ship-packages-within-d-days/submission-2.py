class Solution:

    def check_shipping_possibility(self, weights, days, W_max):
        min_days_needed = 1
        curr_capacity = 0
        for w in weights:

            if w > W_max:
                return False

            if curr_capacity + w > W_max: # need a new day 
                min_days_needed += 1
                curr_capacity = 0

            
            curr_capacity += w
        
        # print("weights {} days {} W_max {} min_days_needed {}".format(weights, days, W_max, min_days_needed))

        return min_days_needed <= days

    def shipWithinDays(self, weights: List[int], days: int) -> int:
        # Idea is to binary search on the answer and check it in linear time

        lo = 0
        hi = sum(weights)
        best_weight = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if self.check_shipping_possibility(weights, days, mid):
                best_weight = mid
                hi = mid - 1
            else:
                lo = mid + 1
        
        return best_weight