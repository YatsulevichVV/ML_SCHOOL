def harmonic_average(numbers):
    return len(numbers) / sum(1 / x for x in numbers)
n = int(input("Введите количество элементов: "))
numbers = []
for i in range(n):
    numbers.append(float(input(f"Элемент {i + 1}: ")))
print(f"Среднее гармоническое: {harmonic_average(numbers):.3f}")
