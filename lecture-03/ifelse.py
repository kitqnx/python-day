num_employees = int(input('Enter the number of empoyees: '))
if num_employees < 50:
    print("This is a small company")
elif num_employees < 250:
    print('This is a medium-sized company ')
elif num_employees >= 250:
    print('This is a large company. ')
elif num_employees == 100:
    print('This is a my company. ')