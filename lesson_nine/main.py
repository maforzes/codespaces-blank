from services import calculator
from services.patients import add_patient
def main():
    print("программа запущена")  
    patients = []

    while True:
        try :
            price = float(input("введите цену: "))
            quantity = int(input("введите количество: "))    
            result_multiplication = calculator.multiplication(price,quantity) 
            result_division = calculator.division(price,quantity)
        except ValueError as e:
            print(f"ошибка: {e}")
            continue 
        except ZeroDivisionError as e:
            print(f"ошибка: {e}")
            continue
        break
    while True: 
        try:
            name = input("Имя пациента (Enter — закончить): ").strip()
            if name == "":
                break
            age = int(input("Введите возраст: "))
        except ValueError as e:
            print(f"ошибка: {e}")
            continue 

        add_patient(patients, name, age)
    print(f"результат умнож.: {result_multiplication} \nрезультат деления: {result_division} \n\n")
    print(f"пациенты: {patients}")
    print (len(patients))
if __name__ == "__main__":
    main()
