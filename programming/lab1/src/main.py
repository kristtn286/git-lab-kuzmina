from math import cos, pi


#while
a = 0.1
b = 2.1
x = a
h1 = float(input('введите шаг h: '))
while x <= b:
    y = x ** 2 - x * pi * cos(pi * x)
    print(x, round(y, 2))
    x += h1



    



