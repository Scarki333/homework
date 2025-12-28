def factorial(value):
    res = 1
    for i in range(1, value +1):
        res *= i
    return res
num = int(input('Введите число: '))
res = factorial(num)
print(res)