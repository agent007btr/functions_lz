def is_even(number): # Функция проверки
    return number % 2 == 0# проверка остатка
print("Проверка числа на чётность")  
num = int(input("Введите целое число: ")) #запрос числа
if is_even(num): #Условие
    print("Число чётное") 
else:
    print("Число нечётное")  