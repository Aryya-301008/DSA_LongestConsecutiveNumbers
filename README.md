# Google_LongestConsecutiveNumbers
This DSA problem is focused on finding the longest consecutive number chain from an integer array without sorting it and expected time complexity is O(n)

# Longest Consecutive Sequence (O(n))

## Problem
Given an unsorted integer array, return the length of the longest consecutive elements sequence.

## Approach
- Convert list to set for O(1) lookup
- Only start expanding when (num - 1) not present
- Expand forward
- Track max length

Time Complexity: O(n)
Space Complexity: O(n)

## Example

Input:  [100, 4, 200, 1, 3, 2]
Output: 4
Explanation: Longest consecutive sequence is [1,2,3,4]