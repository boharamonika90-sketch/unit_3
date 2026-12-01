"""
    24.Write a program to generate random numbers 
    using random module. 
"""
import random

print("Random Number:", random.randint(1, 100))

print("Random Float:", random.random())

numbers = [10, 20, 30, 40, 50]

print("Random Choice:", random.choice(numbers))

random.shuffle(numbers)

print("Shuffled List:", numbers)
