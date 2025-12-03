weight = float(input('Subject weight in kg (Use . NOT ,): \n'))
height = float(input('Subject height in meters (use . NOT ,): \n'))

imc = weight / (height ** 2)
print(f'Subject IMC: {imc} \n')

if imc < 18.5:
    print('subject below ideal weight')
elif imc < 25:
    print('Subject is in ideal weight')
else:
    print('Subject over ideal weight')