class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        mid = 0
        while l < r:
            mid = (r+l)//2
            #if right of num is smaller compare that num
            #if right of num is larger l = ndx+1
            #else if left is bigger compare that num
            #return min(ret, nums[0])
            #[5,1,2,3,4]/[4,5,6,1,2,3]
            if mid-1 >= 0 and nums[mid-1] > nums[mid]:
                return nums[mid]
            elif mid+1 < len(nums) and nums[mid+1] < nums[mid]:
                return nums[mid+1]
            elif nums[mid] < nums[r]:
                r = mid
            else:
                l = mid+1
            #(0,5)[4,5,6*,1,2,3]->(3,5)[4,5,6,1,2*,3]-> (3,4)[4,5,6,1*,2,3] -> return 3
            #(0,4)[5,1,2*,3,4]->(0,2)[5,1*,2,3,4] return 1
            #(0,5)[3,4,5*,6,1,2]->(3,5)[3,4,5,6,1*,2]return 4
            #(0,5) [1,2,*3,4,5,6]->(0,2)[1,*2,3,4,5,6]->(0,1)[1*,2,3,4,5,6]->0,0  
        return nums[mid]
            
        