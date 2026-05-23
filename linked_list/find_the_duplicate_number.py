# As nums is in the range 1 to n+1, we could refer to the value as index for traversal.
# Find the meeting point in list using FLoyd Warshall's algorithm
# Find the start of the cycle, keeping one pointer at meeting point and one pointer at start
# Whenever both the pointer meets, that is the start of cycle.

from typing import List

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        meet = self.find_meeting_point(nums)
        
        return self.find_cycle_start(meet, nums)

    def find_meeting_point(self, nums):

        slow = fast = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        return slow
    
    def find_cycle_start(self, meet, nums):

        pointer = 0
        while pointer != meet:
            pointer = nums[pointer]
            meet = nums[meet]
        
        return pointer