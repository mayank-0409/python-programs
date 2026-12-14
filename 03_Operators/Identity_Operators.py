# Identity Operators - It is an operator which is used to check whether both the variable are pointing to the same memory location or not. It returns True if both the variable are pointing to the same memory location otherwise it returns False.

#  i. is Operator - It returns True if both the variable are pointing to the same memory location otherwise it returns False.
a, b, c = 10, 10, 20
print(a is b)  # Returns True
print(a is c)  # Returns False

#  ii. is not Operator - It returns True if both the variable are not pointing to the same memory location otherwise it returns False.
print(a is not b)  # Returns False
print(a is not c)  # Returns True