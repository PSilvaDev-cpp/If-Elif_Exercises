distance: float = float(input('Ditance in Km (Use . NOT , ): \n'))
cost: float = 0

if distance <= 100:
    cost = 10.00
elif distance > 100 and distance < 200:
    cost = 20.00
else: 
    cost = 30.00
    
print(f'The cost will be {cost}\n')