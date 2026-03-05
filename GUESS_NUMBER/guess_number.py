from random import randint
number = randint(1,100)
#комментар

print('Угадай число от 1 до 100')
while True:
    guess = int(input('Введите число '))
    if guess< number:
        print('ваше число меньше, что задано')
    elif guess > number:
        print('Ваше число больше, чем задано')
    elif guess == number:
        break
print('Отлично, угадали')


