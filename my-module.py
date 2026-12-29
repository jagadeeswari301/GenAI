import module
print(module.a)
print(module.area_of_square(4))

import module as m
print(m.a)

from main1 import calculator
calculator(20,49)

from module import area_of_square 
print(area_of_square(7))

from module import area_of_square as s
print(s(7))

from module import calculator,a
print(a)
print(calculator(10,20))

from module import *
print("value of a from another module is :",a)
print(area_of_square(4))
calculator(3,4)

from module import fun
print(fun(5))




