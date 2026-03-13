def longest_consecutive_sequence(nums):
    if not nums:
        return 0
    num_set = set(nums)
    longest = 0
    for num in num_set:
      if num - 1 not in num_set:
        current_num = num
        length = 1
        while current_num + 1 in num_set:
            current_num += 1
            length += 1
        longest = max(longest, length)
    return longest