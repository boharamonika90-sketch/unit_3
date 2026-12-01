"""
    25.Write a program to display current date and 
    time using date time module.
"""
import datetime

today = datetime.datetime.now()

print("Current Date:", today.date())
print("Current Time:", today.time())
print("Current Date and Time:", today)
