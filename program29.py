"""
    29.Write a program to use re module functions 
    such as match search and find all. 
"""
import re

text = "Python is a programming language"

# match()
print(re.match("Python", text))

# search()
print(re.search("programming", text))

# findall()
text2 = "10 20 30 40"
print(re.findall(r"\d+", text2))
