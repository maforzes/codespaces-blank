#блок названия 
import json 
filename = input("Введите название файла: ")

patient = {
    "name": input("ИМЯ (enter чтобы закончить): "),
    "age" : int(input("ВОЗРАСТ (enter чтобы закончить): "))
}

# Сохраняем словарь в JSON
with open(filename, "w", encoding="utf-8") as file:
    json.dump(patient, file, ensure_ascii=False, indent=4)

# Загружаем словарь из JSON
with open(filename, "r", encoding="utf-8") as file:
    data_dictionary = json.load(file)

print(f"ИМЯ {data_dictionary["name"]}")
      
print(f"возраст {data_dictionary["age"]}")

data_dictionary["age"] = 30
print(data_dictionary)
with open(filename, "w", encoding="utf-8") as file:
    json.dump(data_dictionary, file, ensure_ascii=False, indent=4)


patients = [
    {"name": "Егор", "age": 22},
    {"name": "Маша", "age": 21}
]

patients.append({"name" : "Aртём", "age" : 25})
print(patients[1]["name"])

print(len(patients))
with open("patient_list.json", "w", encoding="utf-8") as file:
    json.dump(patients, file, ensure_ascii=False, indent=4)
with open("patient_list.json", "r", encoding="utf-8") as file:
    loaded_patients = json.load(file)

print(type(loaded_patients))
