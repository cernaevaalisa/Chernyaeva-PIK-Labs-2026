import sys
import math

def read_coefficient(name, value=None):
    while True:
        if value is None:
            value = input(f"Введите коэффициент {name}: ")

        try:
            number = float(value)
            return number

        except ValueError:
            print(f"Ошибка! Коэффициент {name} должен быть числом.")
            value = None

def add_roots(t, roots):
    if t > 0:
        roots.append(math.sqrt(t))
        roots.append(-math.sqrt(t))

    elif t == 0:
        roots.append(0)

def solve_equation(a, b, c):
    print(f"Решаем уравнение {a}x^4 + {b}x^2 + {c} = 0")

    roots = []

    if a == 0:
        if b == 0:
            if c == 0:
                print("Бесконечно много решений.")
            else:
                print("Решений нет.")
        else:
            t = -c / b
            add_roots(t, roots)

    else:
        discriminant = b ** 2 - 4 * a * c

        print(f"Дискриминант: D = {discriminant}")

        if discriminant > 0:
            t1 = (-b + math.sqrt(discriminant)) / (2 * a)
            t2 = (-b - math.sqrt(discriminant)) / (2 * a)

            add_roots(t1, roots)
            add_roots(t2, roots)

        elif discriminant == 0:
            t = -b / (2 * a)
            add_roots(t, roots)

        else:
            print("Действительных корней нет.")

    if roots:
        roots.sort()
        print("Действительные корни:")
        for x in roots:
            print(f"x = {x}")
    elif not (a == 0 and b == 0 and c == 0):
        print("Действительных корней нет.")


def main():
    args = sys.argv[1:]

    if len(args) > 3:
        print("Ошибка: необходимо передать не более 3 коэффициентов.")
        args = []

    a = read_coefficient("A", args[0] if len(args) > 0 else None)
    b = read_coefficient("B", args[1] if len(args) > 1 else None)
    c = read_coefficient("C", args[2] if len(args) > 2 else None)

    solve_equation(a, b, c)

if __name__ == "__main__":
    main()
