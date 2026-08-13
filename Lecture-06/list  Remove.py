fruits_with_duplicates = ['apple', 'banana','apple', 'cherry', 'apple', 'kiwi']
for fruit in fruits_with_duplicates[:]:  # Iterate over a copy of the list
    if fruit == 'apple':
        fruits_with_duplicates.remove(fruit)
print(f'fruits after remove: {fruits_with_duplicates}')