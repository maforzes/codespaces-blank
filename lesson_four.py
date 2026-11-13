temps_list = []
names_list = []
fever_count = 0 

while True:
    name = input("Имя (Enter — конец приёма): ")
    if name == "": 
        break
    temp = float(input(f"температура у пациента {name}? "))
    if temp < 35:
        print("гипотермия")
    elif temp < 37:
        print("норма")
    else:
        print("лихорадка")
        fever_count += 1



    
    print(f"Принимаем {name}")
    names_list.append(name)
    temps_list.append(temp)

if len(temps_list) == 0:
        print("Пациентов не было. Прием закончен.")
else:
    print(f"Всего пациентов: {len(temps_list)}, лихорадка у {fever_count}")
    print(f"Максимальная температура: {max(temps_list)}")
    print(f"Минимальная температура: {min(temps_list)}")
    print(f"Средняя температура: {sum(temps_list) / len(temps_list):.1f}")

max_temp = temps_list.index(max(temps_list))

print(f"самая большая температура у {names_list[max_temp]}")

