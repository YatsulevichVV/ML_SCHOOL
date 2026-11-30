yt = float(input())
ym = float(input()) 
a = abs(yt - ym)
if a < 0.5:
    print('Очень точное предсказание')
elif a < 1.5:
    print('Хорошее предсказание')
elif a < 3:
    print('Приемлимое предсказание')
else:
    print('Плохое предсказание')