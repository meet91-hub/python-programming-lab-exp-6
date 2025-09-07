# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 19:37:46 2025

@author: Meet
"""

num = int(input("Enter a number: "))
num = abs(num)

last_digit = num % 10
while num >= 10:
    num //= 10
first_digit = num
print("First digit:", first_digit)
print("Last digit:", last_digit)