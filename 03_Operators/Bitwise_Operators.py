# Bitwise Operators - These are the operator which will convert the given operand into binary value and it will perform bit by bit operation.

# i. Bitwise AND (&) - It will perform AND operation on each bit of the operand. If both bits are 1 then it will return 1 otherwise it will return 0.
print(5 & 3)  # Output: 1
print(7 & 4)  # Output: 4

# ii. Bitwise OR (|) - It will perform OR operation on each bit of the operand. If any one bit is 1 then it will return 1 otherwise it will return 0.
print(5 | 3)  # Output: 7
print(7 | 4)  # Output: 7

# iii. Bitwise XOR (^) - It will perform XOR operation on each bit of the operand. If both bits are different then it will return 1 otherwise it will return 0.
print(5 ^ 3)  # Output: 6
print(4 ^ 2)  # Output: 6

# iv. Bitwise NOT (~) - It will perform NOT operation on each bit of the operand. It will invert the bits of the operand.
print(~5)  # Output: -6
print(~4)  # Output: -5

# v. Bitwise Left Shift (<<) - It will shift the bits of the operand to the left by the specified number of positions. It will fill the vacant positions with 0.
print(5 << 1)  # Output: 10
print(4 << 2)  # Output: 16

# vi. Bitwise Right Shift (>>) - It will shift the bits of the operand to the right by the specified number of positions. It will fill the vacant positions with 0.
print(5 >> 1)  # Output: 2
print(4 >> 2)  # Output: 1