from math import isclose
from math import copysign
from math import trunc
from math import floor
from math import ceil


float(0.1)
float('1.25')
format(0.1, '.20f')
x = 0.1 + 0.1 + 0.1 
y = 0.3

print(x==y)
print(format(x, '.20f'))
print(format(y, '.20f'))

print(round(x, 3) == round(y,3))
print(isclose(x,y))

print(round(1.25, 0))
print(round(15.5, -1))
print(round(1.25, 1))
print(round(1.35, 1))

#int(x+0.5) works fine for positive numbers
print(int(1.2 + 0.5))
print(int(1.5 + 0.5))

#it doesn't work for negative numbers
print(int(-1.2 + 0.5))
print (int(-1.5 + 0.5))

def round_up(x):
    if x>0:
        return int(x+0.5)
    return int(x - 0.5)

print(round_up(-5))

def round_up(x):
    return int(x + copysign(0.5, x))
print(round_up(25))

#trunc
print("trunc used")
print(trunc(12.2))
print(trunc(12.5))
print(trunc(12.7))

#same as int cast a float to int
print("int used")
print(int(12.2))
print(int(12.5))
print(int(12.7))

#floor(x) returns the largest less than or equal to x

print(floor(12.2))
print(floor(12.5))
print(floor(12.9))

#on neg numbers using floor and trunc
print(floor(-12.7))
print(trunc(-12.7))

#ceil
print(ceil(12.7))
print(ceil(-12.7))

