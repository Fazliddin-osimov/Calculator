# https://t.me/toBeAnMLspecialist
# https://mlpodcast.mave.digital/ep-44

from math import sqrt
calc = True
print('----------------------------------Консольный калькулятор----------------------------------')
while calc:
    a_in = input('Введите число или "stop" для выхода: ')
    if a_in.lower() == 'stop':
        break
    a = int(a_in)
    op = input('Введите операцию (+, -, *, /, %, //, **, sqrt): ').strip()
    if op == 'sqrt':
        print(f'sqrt({a}) = {sqrt(a)}')
        continue
    if op not in ['+', '-', '*', '/', '//', '**', '%', 'sqrt']:
        print('Невозможно делить на ноль')
        continue
    b = int(input('Введите второе число: '))
    if op in ['/', '//', '%'] and b == 0:
        print('Невозможно разделить на ноль')
        continue
    if op == '+':
        print(f'{a} + {b} = {a + b}')
    elif op == '-':
        print(f'{a} - {b} = {a - b}')
    elif op == '*':
        print(f'{a} * {b} = {a * b}')
    elif op == '/':
        print(f'{a} / {b} = {a / b}')
    elif op == '//':
        print(f'{a} // {b} = {a // b}')
    elif op == '**':
        print(f'{a} ** {b} = {a ** b}')
    elif op == '%':
        print(f'{a} % {b} = {((a % b) + b) % b}')
