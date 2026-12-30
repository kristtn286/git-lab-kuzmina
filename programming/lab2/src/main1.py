x = float(input('точка x: '))
y = float(input('точка y: '))
ov1 = (x ** 2) / (2 ** 2) + (y ** 2) / (4 ** 2)
ov2 = (x ** 2) / (4 ** 2) + (y ** 2) / (2 ** 2)
if (ov1 < 1 and ov2 < 1 and y > 0 and x > 0) or (ov1 > 1 and ov2 < 1 and y < 0 and x < -2):
    pr/int('попадает в область')
elif (ov1 > 1 or ov2 > 1 or y < 0 or x < 0) and (ov1 < 1 or ov2 > 1 or y > 0 or x > -2):
    print('не попадает в область')
else: 
    print('лежит на границе')

import random


x = random.randint(-2, 2)
y = random.randint(-2, 2)
c1 = x ** 2 + (y - 1) ** 2 
c2 = (x - 1) ** 2 + y ** 2
c3 = x ** 2 + (y + 1) ** 2
c4 = (x + 1) ** 2 + y ** 2
c5 = x ** 2 + y ** 2
if c4 <= 1 and c5 > 1 and y >= 0:
    print(x, y, 'точка в области M1')
elif c1 <= 1 and c2 <= 1 and c5 > 1:
    print(x, y, 'точка в области M2')
elif c4 <= 1 and c3 <= 1:
    print(x, y, 'точка в области M3')
elif c2 <= 1 and c5 > 1 and x <= 1 and y <= 0:
    print(x, y, 'точка в области M4')
elif -2 <= y <= -1 and -2 <= x <= 0 and c3 > 1:
    print(x, y, 'точка в области M5')
else:
    print(x, y, 'точка не попадает ни в одну область')
    




