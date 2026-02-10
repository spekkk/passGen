import random
import string
from shlex import join

word1 = str(input("Введите первое слово:"))
word2 = str(input('Введите второе слово:'))
number1 = int(input('Введите первое число:'))
number2 = int(input('Введите второе число:'))
ask_use = input('Нужны спец символы?(да/нет):')
if ask_use == 'да':
    b = random.choice('!$*')
list1 = [word1, word2, str(number1), str(number2), b]
random.shuffle(list1)
password = '_'.join(list1)
print('Пароль сгенерирован:', password)



