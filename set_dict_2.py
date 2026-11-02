# Красивый ввод
s = input() # '4 2 -10 2'
lst = s.split(' ')
for i in range(len(lst)):
    lst[i] = int(lst[i])
print(lst)

# map(function_name, list)
print(list(map(int, lst)))

print(list(map(int, input().split(' '))))

# Красивый вывод
lst = ['1', '56', '-6', '12']
print(",".join(lst))

# Задача J
transcription = {
    'А': 'A',
    'Б': 'B',
    'В': 'V',
    'Г': 'G',
    'Д': 'D',
    'Е': 'E',
    'Ё': 'E',
    'Ж': 'ZH',
    'З': 'Z',
    'И': 'I',
    'Й': 'I',
    'К': 'K',
    'Л': 'L',
    'М': 'M',
    'Н': 'N',
    'О': 'O',
    'П': 'P',
    'Р': 'R',
    'С': 'S',
    'Т': 'T',
    'У': 'U',
    'Ф': 'F',
    'Х': 'KH',
    'Ц': 'TC',
    'Ч': 'CH',
    'Ш': 'SH',
    'Щ': 'SHCH',
    'Ы': 'Y',
    'Э': 'E',
    'Ю': 'IU',
    'Я': 'IA',
}

result = ""
s = input()
for ch in s:
    result += transcription[ch]
print(result)

# Задача 3

results = {
    "logistic_regression": [0.81, 0.84, 0.83],
    "random_forest": [0.86, 0.85, 0.88],
    "svm": [0.79, 0.82, 0.80]
}
qualities = {}
for i in results:
    lst = results[i]
    n = len(lst)
    acc = 0
    for j in lst:
        acc += j
    qualities[i] = round(acc / j, 3)
print(qualities)

name = ''
for i in qualities:
    mx = -1
    if mx < qualities[i]:
        mx = qualities[i]
        name = i
print(name)