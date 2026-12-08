class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        mid = 0
        while l < r:
            mid = (r+l)//2
            if mid-1 >= 0 and nums[mid-1] > nums[mid]:
                return nums[mid]
            elif mid+1 < len(nums) and nums[mid+1] < nums[mid]:
                return nums[mid+1]
            elif nums[mid] < nums[r]:
                r = mid
            else:
                l = mid+1
        return nums[mid]
            
        