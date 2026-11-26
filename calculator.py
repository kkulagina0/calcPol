PRIORITY = {"+": 1, "-": 1, "*": 2, "/": 2, "~": 3, "^": 4}


def split_expression(expression):
    parts = []
    number = ""

    for char in expression + " ":
        if char.isdigit() or char == ".":
            number += char
        else:
            if number:
                if number.count(".") > 1 or number == ".":
                    raise ValueError("Неправильное число")
                parts.append(number)
                number = ""

            if char.isspace():
                continue
            if char not in "+-*/^()":
                raise ValueError("Недопустимый символ: " + char)
            parts.append(char)

    return parts


def is_number(value):
    try:
        float(value)
        return True
    except ValueError:
        return False


def to_rpn(expression):
    parts = split_expression(expression)
    output = []
    stack = []
    need_number = True

    if not parts:
        raise ValueError("Пустое выражение")

    for part in parts:
        if is_number(part):
            if not need_number:
                raise ValueError("Пропущена операция")
            output.append(part)
            need_number = False

        elif part == "(":
            if not need_number:
                raise ValueError("Перед скобкой нужна операция")
            stack.append(part)

        elif part == ")":
            if need_number:
                raise ValueError("Ошибка в скобках")
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise ValueError("Лишняя закрывающая скобка")
            stack.pop()
            need_number = False

        else:
            if need_number:
                if part == "-":
                    stack.append("~")
                    continue
                raise ValueError("Пропущено число")

            while stack and stack[-1] != "(":
                top = stack[-1]
                if (
                    PRIORITY[top] > PRIORITY[part]
                    or PRIORITY[top] == PRIORITY[part]
                    and part != "^"
                ):
                    output.append(stack.pop())
                else:
                    break

            stack.append(part)
            need_number = True

    if need_number:
        raise ValueError("Выражение не закончено")

    while stack:
        operation = stack.pop()
        if operation == "(":
            raise ValueError("Не закрыта скобка")
        output.append(operation)

    return output


def calculate_rpn(parts, show_steps=False):
    stack = []

    for part in parts:
        if is_number(part):
            stack.append(float(part))
            continue

        if part == "~":
            if not stack:
                raise ValueError("Не хватает чисел")
            number = stack.pop()
            result = -number
            if show_steps:
                print(f"-{number:g} = {result:g}")
            stack.append(result)
            continue

        if len(stack) < 2:
            raise ValueError("Не хватает чисел")

        b = stack.pop()
        a = stack.pop()

        if part == "+":
            result = a + b
        elif part == "-":
            result = a - b
        elif part == "*":
            result = a * b
        elif part == "/":
            if b == 0:
                raise ZeroDivisionError("Деление на ноль")
            result = a / b
        elif part == "^":
            result = a**b
        else:
            raise ValueError("Неизвестная операция")

        if isinstance(result, complex):
            raise TypeError("Комплексный результат не поддерживается")
        if show_steps:
            print(f"{a:g} {part} {b:g} = {result:g}")
        stack.append(result)

    if len(stack) != 1:
        raise ValueError("Неправильное выражение")
    return stack[0]


def calculate(expression, show_steps=False):
    rpn = to_rpn(expression)
    if show_steps:
        print("ОПЗ:", " ".join(rpn))
        print("Вычисление:")
    return calculate_rpn(rpn, show_steps)


if __name__ == "__main__":
    while True:
        expression = input("Введите выражение (exit для выхода): ")
        if expression.strip().lower() == "exit":
            break
        try:
            answer = calculate(expression, True)
            print(f"Ответ: {answer:g}")
        except (ValueError, ZeroDivisionError, OverflowError) as error:
            print("Ошибка:", error)
