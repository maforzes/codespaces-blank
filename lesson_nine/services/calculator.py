def multiplication (a, b ) :
    total_multiplication = a * b 
    return total_multiplication

def division (a, b) :
    if not isinstance(a, (int, float)):
        raise TypeError("Первое значение обязательно число")
    if not isinstance(b, (int, float)):
        raise TypeError("Второе значение тоже должно быть числом")
    if b == 0:
        raise ZeroDivisionError("Деление на ноль запрещено")

    return a / b
 