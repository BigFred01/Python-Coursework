# List of 15 numbers to check for odd or even
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

# Loop through each number in the list and print whether it is odd or even
for number in numbers:
    if (number % 2 == 0):
        print(str(number) + " is even")
    else:
        print(str(number) + " is odd")
