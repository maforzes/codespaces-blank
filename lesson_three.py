patient_count = int(input("сколько всего пациентов?"))
fever_count = 0 
for i in range(1 , patient_count + 1):
    name = input(f"имя пациента - {i}:")
    temp = float(input(f"температура пациента {name} :"))
    if temp >= 37:
        print(f"{name} - гипертермия")
        fever_count = fever_count + 1
    elif temp < 35:
        print(f"{name} - гипотермия")
    else: 
        print (f"{name} - норма")
print(f"Лихорадка у {fever_count} пациентов")