"""
You are given a string s consisting of lowercase English letters 
and an integer array rotations of the same length as the string.

A rotation operation on a letter advances it forward in the alphabet by one position, 
with wraparound behavior such that 'z' becomes 'a'.

For example:
• rotate('a') = 'b'
• rotate('m') = 'n'
• rotate('z') = 'a'

The rotation array defines cumulative rotation operations: 
for each position i in the array, you must rotate all characters 
from index 0 to index i (inclusive) by rotations[i] positions forward.

More specifically:
• When processing rotations[0], rotate the first character by rotations[0] positions.
• When processing rotations[1], rotate the first two characters by rotations[1] positions.
• When processing rotations[i], rotate the first i + 1 characters by rotations[i] positions.

Return the final transformed string after applying all rotation operations in sequence.

Example 1:
input: s = "abc", rotations = [3,5,9]
output: "rpl"

Example 2:
input: s = "aaa", rotations = [1,2,3]
output: "gfd"

Example 2:
input: s = "xyz", rotations = [1,1,1]
output: "aaa"
"""

"""
Solution:

input: s = "abc", rotations = [3,5,9]
i = 0 -> rotations[i] = 3 -> s = "dbc"
i = 1 -> rotations[i] = 5 -> s = "igc"
i = 2 -> rotations[i] = 9 -> s = "rpl"

- calculate the prefix sum of the rotations array from right to left
- convert s to integers and apply the prefix sum
- convert the resulting array to a string


rotations = [3,5,9]
rot = [0,0,0]
"""

def rotateString(s: str, rotations: list[int]) -> str:
    running_sum = [0] * len(rotations)
    prefix = 0

    for i in range(len(rotations) - 1, -1, -1):
        prefix += rotations[i]
        running_sum[i] = prefix

    s_ascii = [ord(i) for i in s]

    for i in range(len(s_ascii)):
        # new_position = (current_position + rotation) % 26
        # new_char_code = 97 + (new_position)
        position = (s_ascii[i] - ord('a') + running_sum[i]) % 26
        s_ascii[i] = ord('a') + position

    return "".join(chr(i) for i in s_ascii)

"""
Time complexity: O(n) -> the string and rotations array have the same length
Space complexity: O(n) extra space
"""

def rotateStringOptimised(s: str, rotations: list[int]) -> str:
    prefix = 0
    s_ascii = [ord(i) for i in s]

    for i in range(len(rotations) - 1, -1, -1):
        prefix += rotations[i]

        position = (s_ascii[i] - ord('a') + prefix) % 26
        s_ascii[i] = ord('a') + position

    return "".join(chr(i) for i in s_ascii)

print(rotateStringOptimised("abc", [3,5,9]))
