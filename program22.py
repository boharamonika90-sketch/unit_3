"""
    22.Write a program to demonstrate different 
    import mechanisms in Python. 
"""
# Import complete module
import math
print(math.sqrt(25))

# Import specific function
from math import factorial
print(factorial(5))

# Import with alias
import math as m
print(m.pi)

# Import multiple functions
from math import sqrt, pow
print(sqrt(36))
print(pow(2, 3))
