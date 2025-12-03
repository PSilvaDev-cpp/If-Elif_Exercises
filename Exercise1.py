sold_apples: int = 0
sold_bananas: int = 0

sold_apples = input('Type the amount of sold apples\n')
sold_bananas = input('Typoe the amount of sold bananas\n')

if sold_apples > sold_bananas:
    print('More apples were sold')
elif sold_bananas > sold_apples:
    print('More bananas were sold')
else:
    print('The amount of apples and bananas sold were even')
    
    
