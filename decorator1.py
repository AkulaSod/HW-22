from datetime import datetime  

def inf(func):
    def wrapper(nums):
        current_time = str(datetime.now())
        print(f"Date and time: {current_time[:-10]}")
        print(f"Function name: {func.__name__}")
        print('Function arguments:', *nums)
        print(f'Return value: {func(nums)}')
    return wrapper

@inf
def summator(numbers):
    number = sum(numbers) + 1 if sum(numbers) % 2 == 1 else sum(numbers) - 1
    return number

numbers = list(input('Введите числа (через пробел): ').split())
for index in range(len(numbers)):
    numbers[index] = int(numbers[index])
summator(numbers)