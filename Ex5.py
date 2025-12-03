limit: float = 3000
expenses = float(input('Total month expenses: \n'))

if expenses > limit:
    print('You did exceed your expenses limit')
elif expenses == limit:
    print('You did reached your expenses limit')
else:
    print('You are under the expenses limit')

