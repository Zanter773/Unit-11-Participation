from name_function import get_formatted_name

print("Enter q at any time to quit.")
while True:
    first = input('\nPlease give me a first name.\n')
    if first == 'q':
        break
    last = input('\nPlease give me a last name\n')
    if last == 'q':
        break

    formatted_name = get_formatted_name(first, last)
    print(f'\nNeatly Formatted Name: {formatted_name}')