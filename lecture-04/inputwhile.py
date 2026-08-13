score = int(input('Enter a test score: '))
while score < 0 or score > 100:
    print('ERROR: The score cannot be negative')
    print('op greater then 100.')
    score = int (input('Enter the correct score: '))
plus = score + 100
print("Your score: ", plus)