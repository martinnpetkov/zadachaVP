count = int(input("Въведе брой числа: "))

numbers = []

for i in range(count):
    num = int(input(f"Въведете числo: "))
    numbers.append(num)
numbers.sort()
numbers_reversed = numbers[::-1]

print("Числата във възходящ ред: " + str(numbers))
print("Числата във низходящ ред: " + str(numbers_reversed))
