# Add min(tickets[k], tickets[ind]) for every index till k to total_time
# Add min(tickets[k] - 1, tickets[ind]) for every index after k
# Once 0 at k, it will not traverse after k, and return from there.

from typing import List

from collections import deque

class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:

        total_time = 0

        for ind in range(len(tickets)):
            # All the elements before index k will be added till min of tickets in k
            if ind <= k:
                total_time += min(tickets[ind], tickets[k])
            # All the elements after index k will be added till min of tickets in k - 1
            else:
                total_time += min(tickets[ind], tickets[k] - 1)
        
        return total_time