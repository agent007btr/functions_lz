def is_prime(number):
    if number < 2:  #Числа меньше 2
        return False #не простые
    for i in range(2, number):  #перебор 
        if number % i == 0:  # если делится без остатка
            return False  # значит, не простое
    return True  # Если делителей нет
print("Проверка числа на простоту")  
num = int(input("Введите целое число: ")) 
if is_prime(num):  #условие
    print("Число простое") 
else:
    print("Число составное") 