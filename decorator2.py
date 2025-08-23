from datetime import datetime  

def inf(func):
    def wrapper(nums):
        value = func(nums)
        current_time = str(datetime.now())
        with open('inf.txt', 'w', encoding='utf-8') as file:
            file.write(f"Date and time: {current_time[:-10]}\n")
            file.write(f"Function name: {func.__name__}\n")
            file.write("Function arguments: ")
            for num in nums:
                file.write(f'{num} ')
            file.write(f"\nReturn value: {value}")
    return wrapper

@inf
def summator(numbers):
    number = sum(numbers) + 1 if sum(numbers) % 2 == 1 else sum(numbers) - 1
    return number

numbers = list(input('Введите числа (через пробел): ').split())
for index in range(len(numbers)):
    numbers[index] = int(numbers[index])
summator(numbers)