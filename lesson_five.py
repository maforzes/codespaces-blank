

patient = { 
    "name": input("Имя: "),
    "age":int(input("возраст: ")),
    "temperature":float(input("измеренная температура: ")),
    "allergy":input("Аллергия (Если нет ставим - ): ")
}

##здесь начинается карточка пациента 
print ("__________КАРТОЧКА ПАЦИЕНТА__________")
print (f"Имя: {patient["name"]}, {patient["age"]} лет")
#блок температуры
print (f"Темпераутра: {patient["temperature"]}")
if patient["temperature"] < 35:
    print("гипотермия")
    patient["status"] = "Гипотермия"
elif patient["temperature"] < 37:
    print("норма")
    patient["status"] = "Нормотермия"
else:
    print("лихорадка")
    patient["status"] = "лихорадка"
#блок аллергии
if patient["allergy"] == "-":
    print("Аллергии нет")
else:
    print(f"Аллергия: {patient.get("allergy", "не указана")}")
#блок статуса
print(f"Статус: {patient["status"]}")
#перебор словаря dict  
for key, value in patient.items():
    print(f"{key}: {value}")

# контрольная урока 5 - словарь лекарств ъ
## option + 8 = {}; Option + 5 = []
### блок фармы ахахах рецепты 
print("__________РЕЦЕПТ__________")

medicine = {
    "name": input("Название препарата: "),
    "dose": float(input("Дозировка: ")),
    "price": float(input("цена в рублях: "))
}
medicine["manufacturer"] = input("производитель: ")

medicine["dose"] = float(input("введите ещё раз дозировку: "))
for key, value in medicine.items():
    print(f"{key}:{value}")
#производитель 
print(medicine.get("expiration_date", "срок годности не указан"))
print(f"длина словаря: {len(medicine)}")