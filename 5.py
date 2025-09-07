# -*- coding: utf-8 -*-
"""
Created on Sun Sep  7 19:38:37 2025

@author: Meet
"""

num = input("Enter a number: ")
if len(num) == 1:
    print("Swapped number:", num)
else:
    swapped = num[-1] + num[1:-1] + num[0]
    print("Swapped number:", swapped)