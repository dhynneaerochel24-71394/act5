numbers = [12, 7, 5, 18, 24, 9, 30, 11, 16, 3]

even_numbers = []
for number in numbers:
    if number % 2 == 0:
        even_numbers.append(number)

print("Original list:", numbers)
print("Even numbers:", even_numbers)
