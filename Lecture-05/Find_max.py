def find_max(*args):
    if not args:
        return None
    max_value = args[0]
    for number in args:
        if number > max_value:
            max_value = number
    return max_value
resule = find_max(8.5, 5, 7, 2, 8)
print(f'The maximum value is: {resule}')
resule = find_max()
print(f'The maximum value is: {resule}')