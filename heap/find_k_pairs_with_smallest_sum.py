# DS used -> 
    # Heap -> format - [sum(nums1[i], nums2[j]), i, j] -> To choose pair with smallest sum
    # Visited Set -> To leave the pair if already visited
    # Res Array -> To store the result
    
# Since the 2 lists are in sorted order, the 1st element in both lists will give min sum.
# Suppose i represents index on nums1 and j represents index on nums2
# If i + 1 in range add (i+1, j) to heap and j + 1 in range add (i, j+1) to heap
# Add a check if the index pair is visited, then don't add it to the heap

from typing import List
import heapq

class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        
        min_heap = []
        res = []
        visited = set()

        # Both array in ascending order, so sum of 1st element in both the array will be minimum
        heapq.heappush(min_heap, [nums1[0] + nums2[0], 0, 0])
        visited.add((0, 0))
        
        while k > 0:
            total, i, j = heapq.heappop(min_heap)
            res.append([nums1[i], nums2[j]])
            if i + 1 < len(nums1) and (i + 1, j) not in visited:
                heapq.heappush(min_heap, [nums1[i+1] + nums2[j], i+1, j])
                visited.add((i + 1, j))
            if j + 1 <len(nums2) and (i, j + 1) not in visited:
                heapq.heappush(min_heap, [nums1[i] + nums2[j+1], i, j+1])
                visited.add((i, j + 1))
            
            k -= 1
        
        return res