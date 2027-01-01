"""
You are given a positive integer length representing the size of an array, 
and a list of updates where each update is described by three values: [startIndex, endIndex, increment].

Your task is to simulate applying all the updates to an initially zero-filled array of the given length. 
For each update operation, you must add the specified increment value 
to every element in the array from index startIndex to endIndex (both inclusive).

After processing all update operations in the order they are given, return the final state of the array.

Example 1:
Input: length = 5, updates = [[1,3,2],[2,4,3],[0,2,-2]]
Output: [-2,0,3,5,3]

Example 2:
Input: length = 10, updates = [[2,4,6],[5,6,8],[1,9,-4]]
Output: [0,-4,2,2,2,4,4,-4,-4,-4]

Example 3:
Input: length = 5, updates = [[1,3,5]]
Output: [0,5,5,5,0]
"""

"""
Solution:

length = 5
arr = [0, 0, 0, 0, 0]
update1 ([1,3,2]) -> arr = [0, 2, 2, 2, 0]
update2 ([2,4,3]) -> arr = [0, 2, 5, 5, 3]
update3 -> arr = [-2, 0, 3, 5, 3] -> final arr state

1. create a zero-filled array of the given length
2. loop through updates to extract the indexes and increment
3. loop through the array at the specified indexes and apply the increment
4. return the final array at the end of updates loop
"""

def updateArray(length: int, updates: list[list[int]]) -> list:
    initial_arr = [0] * length

    for update in updates:
        start, end, increment = update

        for i in range(start, end + 1):
            initial_arr[i] += increment

    return initial_arr

# Time complexity: O(mn)

"""
Optimisation:

length = 5

1. create a zero-filled array of length `length + 1`
2. record what happens at the boundary of index changes;
add the change to the beginning and subtract it at the end + 1.
3. take a prefix sum of the final array after applying all updates
4. return the array

arr = [0, 0, 0, 0, 0, 0]
update1: [1,3,2] -> [0, 2, 0, 0, -2, 0]
update2: [2,4,3] -> [0, 2, 3, 0, -2, -3]
update3: [0,2,-2] -> [-2, 2, 3, 2, -2, -3]
prefix sum = [-2, 0, 3, 5, 3, 0]
arr = prefix[:5] -> [-2, 0, 3, 5, 3]

Pattern: Prefix sum
"""

def updateArrayOptimised(length: int, updates: list[list[int]]) -> list:
    initial_arr = [0] * (length + 1)

    for update in updates:
        start, end, increment = update

        initial_arr[start] += increment
        initial_arr[end + 1] -= increment

    prefix = 0
    for i in range(len(initial_arr)):
        prefix += initial_arr[i]
        initial_arr[i] = prefix

    return initial_arr[:length]

# Time complexity: O(m + n)





"""Tests"""
import unittest

class TestUpdateArray(unittest.TestCase):
    def test_overlapping_updates(self):
        expected = [-2, 0, 3, 5, 3]
        updates = [[1,3,2], [2,4,3], [0,2,-2]]

        self.assertEqual(updateArray(5, updates), expected)
        self.assertEqual(updateArrayOptimised(5, updates), expected)

    def test_no_updates(self):
        self.assertEqual(updateArray(4, []), [0,0,0,0])
        self.assertEqual(updateArrayOptimised(4, []), [0,0,0,0])

    def test_single_element_array(self):
        self.assertEqual(updateArray(1, [[0,0,7]]), [7])
        self.assertEqual(updateArrayOptimised(1, [[0,0,7]]), [7])

    def test_entire_array_update(self):
        expected = [-2,-2,-2,-2]
        updates = [[0,3,-2]]

        self.assertEqual(updateArray(4, updates), expected)
        self.assertEqual(updateArrayOptimised(4, updates), expected)


if __name__ == '__main__':
    unittest.main()
