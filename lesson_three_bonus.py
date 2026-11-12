
patient_counter = 0
fever_count = 0 
while True:
    name = input("Имя (Enter — конец приёма): ")
    if name == "": 
        break
    temp = float(input(f"температура у пациента {name}?"))
    if temp < 35:
        print("гипотермия")
    elif temp < 37:
        print("норма")
    else:
        print("лихорадка")
        fever_count += 1

    patient_counter += 1
    print(f"Принимаем {name}")

print(f"Всего пациентов: {patient_counter}, лихорадка у {fever_count}")

