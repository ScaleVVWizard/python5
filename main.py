
import sys
import math
import functools
from typing import List, Generator, Callable, Any, Optional, Dict, Tuple

# ============================================================================
# map, filter
# ============================================================================

def task1() -> None:
    """№1  - map и filter."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 1 (map/filter)")
    print("=" * 60)
    
    numbers = [3, 5, 12, 18, 22, 36, 45, 81, 7]
    print(f"Исходный список: {numbers}")
    
    result1 = list(filter(lambda x: x < 5, numbers))
    print(f"1. Элементы меньше 5: {result1}")
    
    result2 = list(map(lambda x: x / 2, numbers))
    print(f"2. Элементы, разделенные на два: {result2}")
    
    result3 = list(map(lambda x: x / 2, filter(lambda x: x > 17, numbers)))
    print(f"3. Элементы больше 17, разделенные на два: {result3}")
    
    result4 = sum(map(lambda x: x ** 2, filter(lambda x: 10 <= x <= 99 and x % 9 == 0, numbers)))
    print(f"4. Сумма квадратов двузначных чисел, делящихся на 9: {result4}")


# ============================================================================
# Генераторы
# ============================================================================

def task2() -> None:
    """№2  - генератор факториалов."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 2 (генератор факториалов)")
    print("=" * 60)
    
    n = 7
    print(f"n = {n}")
    
    def factorials(n: int) -> Generator[int, None, None]:
        fact = 1
        for i in range(1, n + 1):
            fact *= i
            yield fact
    
    result = list(factorials(n))
    print(' '.join(map(str, result)))


def task3() -> None:
    """№3  - генератор квадратов чисел Фибоначчи."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 3 (генератор квадратов чисел Фибоначчи)")
    print("=" * 60)
    
    n = 7
    print(f"n = {n}")
    
    def square_fibonacci(n: int) -> Generator[int, None, None]:
        a, b = 1, 1
        for _ in range(n):
            yield a * a
            a, b = b, a + b
    
    result = list(square_fibonacci(n))
    print(' '.join(map(str, result)))


def task4() -> None:
    """№4  - генератор букв русского алфавита."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 4 (генератор букв русского алфавита)")
    print("=" * 60)
    
    def russian_alphabet_generator() -> Generator[str, None, None]:
        alphabet = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
        for letter in alphabet:
            yield letter
    
    print(' '.join(russian_alphabet_generator()))


def task5() -> None:
    """№5  - генераторное выражение для букв русского алфавита."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 5 (генераторное выражение)")
    print("=" * 60)
    
    alphabet = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
    alphabet_gen = (letter for letter in alphabet)
    print(' '.join(alphabet_gen))

# ============================================================================
# Функция как объект
# ============================================================================

def task6() -> None:
    """№6  - возвращает функцию для арифметической операции."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 6 (арифметическая операция)")
    print("=" * 60)
    
    def arithmetic_operation(operation: str) -> Callable:
        ops = {
            '+': lambda x, y: x + y,
            '-': lambda x, y: x - y,
            '*': lambda x, y: x * y,
            '/': lambda x, y: x / y
        }
        return ops.get(operation)
    
    op = arithmetic_operation('+')
    print(f"operation = arithmetic_operation('+')")
    print(f"operation(1, 4) = {op(1, 4)}")


def task7() -> None:
    """№7  - проверяет, все ли объекты имеют одинаковую характеристику."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 7 (same_by)")
    print("=" * 60)
    
    def same_by(characteristic: Callable, objects: list) -> bool:
        if not objects:
            return True
        first = characteristic(objects[0])
        return all(characteristic(obj) == first for obj in objects)
    
    values1 = [0, 2, 10, 6]
    values2 = [1, 2, 3, 4]
    
    print(f"values = {values1}")
    if same_by(lambda x: x % 2, values1):
        print("same")
    else:
        print("different")
    
    print(f"\nvalues = {values2}")
    if same_by(lambda x: x % 2, values2):
        print("same")
    else:
        print("different")


def task8() -> None:
    """№8  - печатает таблицу бинарной операции."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 8 (таблица умножения)")
    print("=" * 60)
    
    def print_operation_table(operation: Callable, num_rows: int = 9, num_columns: int = 9) -> None:
        for i in range(1, num_rows + 1):
            row = [str(operation(i, j)) for j in range(1, num_columns + 1)]
            print(' '.join(row))
    
    print("print_operation_table(lambda x, y: x * y):")
    print_operation_table(lambda x, y: x * y)
    
    print("\nprint_operation_table(lambda x, y: x * y, 5):")
    print_operation_table(lambda x, y: x * y, 5)


def task9() -> None:
    """№9  - проверяет пароль и вызывает коллбэки."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 9 (ask_password)")
    print("=" * 60)
    
    def ask_password(login: str, password: str, success: Callable, failure: Callable) -> None:
        login = login.lower()
        password = password.lower()
        
        vowels = set('aeiouy')
        
        password_vowels = sum(1 for ch in password if ch in vowels)
        password_consonants = [ch for ch in password if ch not in vowels]
        login_consonants = [ch for ch in login if ch not in vowels]
        
        wrong_vowels = password_vowels != 3
        wrong_consonants = password_consonants != login_consonants
        
        if not wrong_vowels and not wrong_consonants:
            success(login)
        elif wrong_vowels and wrong_consonants:
            failure(login, "Everything is wrong")
        elif wrong_vowels:
            failure(login, "Wrong number of vowels")
        else:
            failure(login, "Wrong consonants")
    
    def main(login: str, password: str) -> None:
        def success_callback(login: str) -> None:
            print(f"Привет, {login}!")
        
        def failure_callback(login: str, err: str) -> None:
            print(f"Кто-то пытался притвориться пользователем {login}, но в пароле допустил ошибку: {err.upper()}.")
        
        ask_password(login, password, success_callback, failure_callback)
    
    print("Пример 1:")
    main("anastasia", "nysatos")
    
    print("\nПример 2:")
    main("eugene", "aangi")
    
    print("\nПример 3 (ask_password с лямбда-коллбэками):")
    ask_password("anastasia", "nysatos", lambda login: print('super'), lambda login, err: print('bad'))

# ============================================================================
# Стандартные функции для работы с итераторами и коллекциями
# ============================================================================

def task10() -> None:
    """№10  - сортировка слов без учета регистра."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 10 (сортировка слов)")
    print("=" * 60)
    
    words = input("Введите слова через пробел: ").split()
    print(' '.join(sorted(words, key=str.lower)))

def task11() -> None:
    """№11  - сортировка по убыванию модуля."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 11 (сортировка по модулю)")
    print("=" * 60)
    
    input_string = "3 6 -8 2 -78 1 23 -45 9"
    print(f"Ввод: {input_string}")
    numbers = list(map(int, input_string.split()))
    sorted_numbers = sorted(numbers, key=abs, reverse=True)
    print(f"Вывод: {' '.join(map(str, sorted_numbers))}")


def task12() -> None:
    """№12  - сортировка точек по расстоянию от (0,0)."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 12 (сортировка точек)")
    print("=" * 60)
    
    points = [(5, 5), (1, 2), (3, 4), (2, 1), (0, 5), (1, 0)]
    print(f"Точки: {points}")
    
    sorted_points = sorted(points, key=lambda p: (p[0]**2 + p[1]**2, p[0], p[1]))
    
    print("Отсортированные точки:")
    for point in sorted_points:
        print(point[0], point[1])


def task13() -> None:
    """№13  - поиск нулей в таблице."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 13 (поиск нулей)")
    print("=" * 60)
    
    table = [
        "64 33 79 56 78 70 45 71 82 3",
        "96 27 8 36 72 14 91 10 21 65",
        "95 28 91 23 78 38 21 50 64 37",
        "97 54 94 6 48 17 37 19 78 58",
        "69 58 35 1 70 24 60 17 3 11",
        "48 9 13 23 82 49 79 55 29 53",
        "9 2 67 90 8 17 34 55 49 63",
        "98 98 23 71 66 57 15 94 34 81",
        "58 37 32 29 18 19 53 46 95 19",
        "41 24 95 47 58 17 74 69 62 4"
    ]
    
    print("Таблица:")
    for row in table:
        print(row)
    
    numbers = []
    for row in table:
        numbers.extend(map(int, row.split()))
    
    has_zero = any(num == 0 for num in numbers)
    print(f"\nРезультат: {has_zero}")


def task14() -> None:
    """№14  - нумерация слов, начинающихся с большой буквы."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 14 (нумерация слов)")
    print("=" * 60)
    print("Введите текст (для завершения введите пустую строку):")
    
    import sys
    
    words_dict = {}
    word_counter = 0
    all_words = []
    
    for line in sys.stdin:
        line = line.rstrip('\n')
        if not line:
            break
        for word in line.split():
            if word not in words_dict:
                words_dict[word] = word_counter
                word_counter += 1
            all_words.append(word)
    
    result = []
    for word in sorted(set(word for word in all_words if word and word[0].isupper())):
        result.append(f"{words_dict[word]} {word}")
    
    print('\n'.join(result))


def task15() -> None:
    """№15  - минимальное значение через reduce."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 15 (минимальное значение через reduce)")
    print("=" * 60)
    print("Введите слова (для завершения введите пустую строку):")
    
    import sys
    import functools
    
    words = []
    for line in sys.stdin:
        line = line.rstrip('\n')
        if not line:
            break
        words.extend(line.split())
    
    if words:
        result = functools.reduce(lambda a, b: a if a < b else b, words)
        print(f"Минимальное значение: {result}")
    else:
        print("Список пуст")


def task16() -> None:
    """№16  - НОД для списка чисел через reduce."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 16 (НОД через reduce)")
    print("=" * 60)
    print("Введите натуральные числа через пробел: ")
    
    import sys
    import math
    import functools
    
    input_line = sys.stdin.readline().strip()
    if not input_line:
        input_line = input().strip()
    
    numbers = list(map(int, input_line.split()))
    print(f"Числа: {numbers}")
    
    if numbers:
        result = functools.reduce(lambda a, b: math.gcd(a, b), numbers)
        print(f"НОД всех чисел: {result}")
    else:
        print("Список пуст")


# ============================================================================
# Декораторы
# ============================================================================

def task17() -> None:
    """№17  - декоратор с запросом пароля."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 17 (декоратор check_password)")
    print("=" * 60)
    
    CORRECT_PASSWORD = "secret123"
    
    def check_password(func: Callable) -> Callable:
        def wrapper(*args, **kwargs):
            password = input("Введите пароль: ")
            if password == CORRECT_PASSWORD:
                return func(*args, **kwargs)
            print("В доступе отказано")
            return None
        return wrapper
    
    @check_password
    def make_burger(meat, withOnion=False, withTomato=True):
        return f"Бургер с {meat}, лук: {withOnion}, томат: {withTomato}"
    
    result = make_burger("говядиной")
    if result:
        print(result)


def task18() -> None:
    """№18  - генератор декораторов."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 18 (генератор декораторов)")
    print("=" * 60)
    
    def check_password(password: str) -> Callable:
        def decorator(func: Callable) -> Callable:
            def wrapper(*args, **kwargs):
                user_password = input("Введите пароль: ")
                if user_password == password:
                    return func(*args, **kwargs)
                print("В доступе отказано")
                return None
            return wrapper
        return decorator
    
    @check_password("mysecret")
    def make_burger(meat, withOnion=False, withTomato=True):
        return f"Бургер с {meat}, лук: {withOnion}, томат: {withTomato}"
    
    result = make_burger("курицей")
    if result:
        print(result)


def task19() -> None:
    """№19  - декоратор кэширования."""
    print("\n" + "=" * 60)
    print("ЗАДАЧА 19 (декоратор cached)")
    print("=" * 60)
    
    def cached(func: Callable) -> Callable:
        cache: Dict[Tuple, Any] = {}
        
        def wrapper(*args, **kwargs):
            key = args + tuple(sorted(kwargs.items()))
            if key not in cache:
                print(f"Вычисляю {args}...")
                cache[key] = func(*args, **kwargs)
            else:
                print(f"Беру из кэша {args}...")
            return cache[key]
        
        return wrapper
    
    @cached
    def fib(n: int) -> int:
        if n <= 2:
            return 1
        return fib(n - 1) + fib(n - 2)
    
    print(f"fib(10) = {fib(10)}")
    print(f"fib(10) = {fib(10)}")  


# ============================================================================
# Запуск всех задач
# ============================================================================

if __name__ == "__main__":
    print("ЛАБОРАТОРНАЯ РАБОТА 5")
    
    task1()
    task2()
    task3()
    task4()
    task5()
    task6()
    task7()
    task8()
    task9()
    task10()
    task11()
    task12()
    task13()
    task14()
    task15()
    task16()
    
    print("\n" + "=" * 60)
    print("ЗАДАЧИ 17-19 (декораторы с вводом пароля)")
    print("=" * 60)
    print("Примечание: для задач 17 и 18 нужно ввести пароль")
    print("Пароль для задачи 17: secret123")
    print("Пароль для задачи 18: mysecret")
    print()
    
    task17()
    task18()
    task19()
    
    print("\n" + "=" * 60)
    print("=" * 60)