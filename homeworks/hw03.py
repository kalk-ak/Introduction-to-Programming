import random

target = random.randint(1, 10)
num = int(input('Enter an integer: '))
if num > target:
    print('Too High')
elif num < target:
    print('Too Low')
else:
    print('Equal')
print(f'The target was {target}')
