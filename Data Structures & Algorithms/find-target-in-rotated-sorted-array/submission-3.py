class Solution:
    

    def search(self, nums: List[int], target: int) -> int:
        lo = 0
        num = nums
        high = len(num) - 1

        while lo <= high:
            mid = (lo + high) // 2
            print("lo {} mid {} high {} ".format(lo, mid, high))
            if num[mid] == target:
                return mid
            # print(list(enumerate(num)))
            if num[mid] < target <= num[high] or (num[mid] > num[high] and (target > num[mid] or target <= num[high])):
                lo = mid + 1
            else:
                high = mid - 1
            
        return -1