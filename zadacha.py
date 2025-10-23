count = int(input("Въведе брой числа: "))

numbers = []

for i in range(count):
    num = int(input(f"Въведете числo: "))
    numbers.append(num)
numbers.sort()

print("Числата във възходящ ред: ")
print(*numbers)