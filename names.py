from name_function import get_formatted_name

print("Enter q at any time to quit.")
while True:
    first = input('\nPlease give me a first name: ')
    if first == 'q':
        break
    last = input('Please give me a last name: ')
    if last == 'q':
        break
    middle = input('Please give me a middle name if you have one.\nPress enter if you do not have one. ')
    if middle == 'q':
        break

    formatted_name = get_formatted_name(first, middle, last)
    print(f'\nNeatly Formatted Name: {formatted_name}')