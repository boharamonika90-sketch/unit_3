"""
    30.Write a program to extract specific information 
    from a text file using regular expressions. 
"""
import re

with open("data.txt", "w") as f:
    f.write("Contact: 9876543210\n")
    f.write("Age: 22\n")

with open("data.txt", "r") as f:
    text = f.read()

numbers = re.findall(r"\d+", text)

print("Extracted Information:", numbers)
