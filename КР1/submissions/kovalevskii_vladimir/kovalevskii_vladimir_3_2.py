a = int(input('Введите количество элементов: '))
x = 0
lst = []
for i in range(a):
    b = int(input())
    x = 1/b
    print('b:', b)
    print('x:', x)
    lst.append(x)

for i in range(len(lst)):
    lst[i] = float(lst[i])
print('lst:', lst)
mass = set(sorted(lst))

def harmonic_average(massive):
    answer = round(len(massive) / sum(massive), 3)
    return answer

print('mass:', mass)
print('answer:', harmonic_average(mass)) #2.19