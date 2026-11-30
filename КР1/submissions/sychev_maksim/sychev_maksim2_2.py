y_true = int(input('верное значение'))
y_pred = int(input('предсказание модели машинного обучения'))
error = abs(y_true - y_pred)
if error < 0.5:
    print('очень точное предсказание')
elif error < 1.5:
    print('хорошее предсказание')
elif error < 3:
    print('приемлемое предсказание')
else:
    print('плохое предсказание')
    
    
