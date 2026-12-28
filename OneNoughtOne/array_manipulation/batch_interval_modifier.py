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
update1 -> arr = [0, 2, 2, 2, 0]
update2 -> arr = [0, 2, 5, 5, 3]
update3 -> arr = [-2, 0, 3, 5, 3] -> final arr state

1. create a zero-filled array of the given length
2. loop through updates to extract the indexes and increment
3. loop through the array at the specified indexes and apply the increment
4. return the final array at the end of updates loop
"""

def updateArray(length: int, updates: list[list[int]]) -> list:
    arr = [0] * length

    for x in updates:
        start_index, end_index, update = x

        for i in range(start_index, end_index + 1):
            arr[i] += update

    return arr

# Time complexity: O(mn)
