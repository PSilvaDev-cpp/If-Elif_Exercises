min: float = 5
average: float = 0

grades = [0, 0, 0]

grades[0] = float(input('Grade 1: \n'))
grades[1] = float(input('Grade 2: \n'))
grades[2] = float(input('Grade 3: \n'))

average = sum(grades) / len(grades)

if average < 5:
    print('Reproved \n')
elif average >= 5 and average < 7:
    print('Recuperation')
else: 
    print('Aproved')
    