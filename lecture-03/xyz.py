x = float(input('x: '))
y = float(input('y: '))
z = float(input('z: '))
if x < y and y < z:
    print('x is less than y and y is less than z')
if x< y or y > z:
    print('Either x is less than y ot y is greater than z')
if not (x > y):
    print('x is not greater than y')