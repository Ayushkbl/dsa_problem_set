# Create a dictionary based on student's preference
# Traverse through each index in sandwiches
# If the student has preference to the sandwich, give the sandwich to student
# Giving sandwich to student reduces 1 value from dictionary
# If no student is ready to take sandwich, count the left student and return.
# If traversed through the whole sandich list, then return 0.

from typing import List

from collections import Counter

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        
        ind = 0
        student_preference_count = Counter(students)

        while ind < len(sandwiches):
            if sandwiches[ind] in student_preference_count and student_preference_count.get(sandwiches[ind], 0) > 0:
                student_preference_count[sandwiches[ind]] -= 1
            else:
                return student_preference_count.get(0, 0) + student_preference_count.get(1, 0)
            ind += 1
        
        return 0