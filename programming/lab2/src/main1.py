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




