# Control Statements are the statements which will control the flow of execution of program.
# In python control statements get classified into two types:

# 1. Looping Statements

# 2. Conditional [Decisional] Statements - Conditional statements are the control statements which will control the flow of execution of program. Conditional statement are those statement which will decide what to be done if the conditin is True and what to be done if the condition is False.
# It is classified into 4 types:

# 1. if - It is a keyword which will check wether the condition is True or False. If the condition is True then it will execute the block of code inside the if statement otherwise it will skip the block of code inside the if statement.
# Syntax - if condition:
#              Statement

# Q : Write a program to check whether the given number is even or odd using if statement.
num = 3
if num % 2 == 0:
    print("is even")

# Q : Write a program to check whether the given number is positive.
num = -3    
if num >= 0:
    print("The given number is positive")

# Q : Write a program to check whether the the given number is divisible by 5 and 3.
num = 7
if num % 5 == 0 and num % 3 == 0:
    print("The given number is divisible by 5 and 3")

# Q : Write a program to check whether the given string starts with vowel.
st = "apple"
if st.startswith(('a', 'e', 'i', 'o', 'u')):
    print("The given string starts with vowel")

# Q : Write a program to check whether the given character is uppercase.
st = "Mayank"
if st.upper() == st:
    print("The given character is uppercase")

# Q : Write a program to check whether the given data is list.
data = [1,2,3]
if type(data) == list:
    print("The given data is list")

# 2. if-else 
# Syntax - if condition:
#              Statement
#          else:
#              Statement

# Q : Write a program to check whether the given charater is lower case or not.
data = "a"
if data.islower():
    print("The given character is lower case")
else:
    print("The given character is not lower case")

# Q : Write a program to check whether the given character is special symbol or not.
data = "@"
if data.isalpha() or data.isdigit():
    print("The given character is not special symbol")
else:
    print("The given character is special symbol")

# Q : Write a program to check whether the given data is single value datatype or not.
data = 10
if type(data) in (int, float, complex, bool, str):
    print("The given data is single value datatype")
else:
    print("The given data is not single value datatype")

# Q : Write a program to check whether the given string is having more than 5 character or not.
data = "Hello"
if len(data) > 5:
    print("The given string is having more than 5 character")
else:
    print("The given string is not having more than 5 character")

# 3. if-elif-else 

# 4. nested if - Writing an if statement inside another if statement is called as nested if statement. We can have n number of if condition inside the fingle if condition. When the first condition is mandatory to go for the second condition, then we will make use of this nested if statements.
# Syntax - if condition:
#              if condition:
#                  Statement
#              else:
#                  Statement
#          else:
#              Statement


# Q : Write a program to check whether the given data is string or not if it is a string check whether the length of the string is multiple of 5 or not.
data = "HelloWorld"
if type(data) == str:
    if len(data) % 5 == 0:
        print("The given string is multiple of 5")
    else:
        print("The given string is not multiple of 5")

# Q : Write a program to check whether the given data is collection datatype or not if it is a collection then check it is mutable or immutable.
data = [1, 2, 3]
if type(data) in (list, tuple, set):
    if isinstance(data, list):
        print("The given data is a mutable list")
    else:
        print("The given data is an immutable tuple or set")

# Q : Write a program to check whether the given data is list or not if it is a list then check whether it is having a middle value or not.
data = [1, 2, 3]
if type(data) == list:
    if len(data) % 2 != 0:
        print("The given list is having a middle value")
    else:
        print("The given list is not having a middle value")

# Q : Write a program to check greatest 3 integer number without using and operator and elif keyword.
