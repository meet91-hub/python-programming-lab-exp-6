# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 19:36:20 2025

@author: Meet
"""

n = int(input("Enter a positive number: "))

if n > 0:
    total = n * (n + 1) // 2
    print("Sum =", total)
else:
    print("Please enter a number greater than 0.")