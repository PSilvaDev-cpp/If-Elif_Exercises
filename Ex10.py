income = float(input('Income: \n'))
quota = float(input('Desired quota: \n'))

if income < 2000.00 or quota > (30 / 100) * income:
    print('Denied')
else:
    print('Granted')
