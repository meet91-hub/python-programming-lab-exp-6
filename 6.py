# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 19:39:19 2025

@author: Meet
"""

number = int(input("Enter a number: "))
n = abs(number)
product = 1

while n > 0:
    digit = n % 10
    product *= digit
    n //= 10

print("Product of digits:", product)