"""
You are managing a scheduling system for n time slots, numbered sequentially from 1 to n.

You are given a list of reservations, where each reservation is represented as a triplet 
[startSlot, endSlot, quantity]. This indicates that a quantity of quantity units has been 
reserved for every time slot in the range from startSlot to endSlot (inclusive).

Your task is to compute an array result of length n, where result[i] represents the total 
quantity of reservations that cover time slot i + 1 (using 1-based indexing for the slots).

Example 1:
input: reservations = [[1,2,10],[2,3,20],[2,5,25]], n = 5
output: [10,55,45,25,25]

Example 2:
input: reservations = [[1,2,10],[2,2,15]], n = 2
output: [10,25]

Example 3:
reservations = [[1,3,5]], n = 3
output: [5,5,5]
"""

"""
Solution:

reservations = [[1,2,10],[2,3,20],[2,5,25]], n = 5
result = [0,0,0,0,0,0,0]

1. 
start, end, quantity = 1,2,10
result = [0,10,0,-10,0,0,0]
2.
start, end, quantity = 2,3,20
result = [0,10,20,-10,-20,0,0]
3.
start, end, quantity = 2,5,25
result = [0,10,45,-10,-20,0,-25]

prefix sum: result = [0,10,55,45,25,25,0]
result[1:n+1] = [10,55,45,25,25]
"""

def scheduleReservations(reservations: list[list[int]], n: int) -> list[int]:
    result = [0] * (n + 2)

    for reservation in reservations:
        start, end, quantity = reservation

        result[start] += quantity
        result[end + 1] -= quantity

    prefix = 0

    for i in range(len(result)):
        prefix += result[i]
        result[i] = prefix

    return result[1:n+1]

"""
Time complexity: O(n+m)
Space complexity: O(n)
"""

result = scheduleReservations([[1,3,5]], 3)
print(result)
