"""
    26.Write a program to perform file and directory 
    operations using os and sys modules. 
"""
import os
import sys

# Create directory
os.makedirs("MyFolder", exist_ok=True)

# Current directory
print("Current Directory:", os.getcwd())

# List files and folders
print("Files:", os.listdir("."))

# Python version
print("Python Version:", sys.version)

# Command line arguments
print("Arguments:", sys.argv)
