A = int(input('Number of days needed for Task A:\n'))
B = int(input('Number of days needed for Task B:\n'))
C = int(input('Number of days needed for Task C:\n'))

if A < 0 or B < 0 or C < 0:
    print('Error: Number of days for the task MUST be higher than 0 \n')
    exit
else:
    total:int = sum([A,B,C])
    print(f'Total of days needed: {total} ')