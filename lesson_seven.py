#калькулятор значений 
while True: 
    try:
        medicine = {
            "name" : input("Название: "),
            "dose" : float(input("Дозировка: ")),           
            "quanity" : int(input("Количество: "))
     }
        if medicine["dose"] <= 0 or medicine["quanity"] <= 0:
           raise ValueError("Значения должны быть больше нуля")
    
        print(f"печатаю для {medicine["name"]}")
        print(f"Ответ: {medicine["dose"] / medicine["quanity"]}")
          
    except ValueError as e:
        print(f"Ошибка: {e}")
    except ZeroDivisionError : 
        print("количество не может быть 0")
    else: 
        print("расчёт успешно выполнен")
        break
    finally: 
        print("работа калькулятора завершена")