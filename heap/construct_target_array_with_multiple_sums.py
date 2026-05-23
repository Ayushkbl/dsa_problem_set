# Data Structure used -
    # maxHeap -> To track the maximum element in the array
# Create a maxHeap of the target array
# Choose largest element create max_val and l_sum = sum(maxHeap) - max_val
# If l_sum <= 0 or l_sum >= max_val, then array could not be formed.
# Calculate new_val = max_val - l_sum and push into heap (use max_val % l_sum optimised)
# Repeat the above processes until all the values of max_heap is 1

import heapq
from typing import List

class Solution:
    def isPossible(self, target: List[int]) -> bool:
        
        max_heap = [-val for val in target]
        l_sum = sum(target)
        heapq.heapify(max_heap)

        while max_heap and max_heap[0] * -1 > 1:
            max_val = heapq.heappop(max_heap) * -1
            l_sum = l_sum - max_val
            if l_sum <= 0 or l_sum >= max_val:
                return False
            
            new_val = max_val % l_sum
            l_sum += new_val
            heapq.heappush(max_heap, -new_val if new_val > 0 else -l_sum)
        
        return True