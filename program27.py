"""
    27.Write a program to copy move and delete files 
    using shut il module.
"""
import shutil
import os

# Create source file
with open("source.txt", "w") as f:
    f.write("Hello Python")

# Copy file
shutil.copy("source.txt", "copy.txt")
print("File Copied")

# Move file
shutil.move("copy.txt", "moved.txt")
print("File Moved")

# Delete file
os.remove("moved.txt")
print("File Deleted")
