print(help("modules"))

print(help("math"))

a = 10
def area_of_square(side):
    return side**2

def calculator(a,b):
    # a = 10
    # b = 20
    print(a+b)
    print(a-b)

import math 
import random

print(math.sqrt(25))
print(math.floor(34.67))

import math
print(dir(math))

import random
print(dir(random))

import time
print(dir(time))

def fun(n):
    if n == 1:
        return 1
    return n*fun(n-1)
