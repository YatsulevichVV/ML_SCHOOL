Ytrue = int(input('Истинное значение: '))
Ypred = int(input('Предсказание модели ML: '))

if Ytrue > Ypred:
    E = Ytrue - Ypred
else:
    E = Ypred - Ytrue

if E < 0.5:
    print('Очень хорошее пердсказание')
elif E < 1.5:
    print('Хорошее предсказание')
elif E < 3:
    print('Приемлемое предсказание')
else:
    print('Плохое предсказание')
