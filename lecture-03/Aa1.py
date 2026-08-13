inchar = input('Input one cheracter ')
if inchar >= 'A' and inchar <= 'Z':
    print('You in Upper case letter ')
elif inchar >= 'a' and inchar <= 'z':
    print('You in put lower case letter')
elif inchar >= '0' and inchar <= '9':
    print('You in put number ', inchar)
else :
    print("It's not a letter or number"), inchar