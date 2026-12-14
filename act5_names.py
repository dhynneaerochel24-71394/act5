names = []

for numbers in range(1, 6):
    name = input(f"Enter name {numbers}: ")
    names.append(name)

print("\nNames in reverse order:", names[::-1])
print("Names in alphabetical order:", sorted(names))

print("Original list:", names)
