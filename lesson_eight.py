#блок названия 
from datetime import date
current_year = int(date.today().year)
filename = input("Введите название файла: ")

#блок ввода данных пациента 
def add_patient(filename, patient):
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"Имя: {patient["name"]} \n {current_year - int(patient['age'])} год рождения \n\n")

while True: 
    patient = {
        "name": input("ИМЯ (enter чтобы закончить): "),
        "age" : input("ВОЗРАСТ (enter чтобы закончить): ")
    }
    if patient["name"] == "" or patient["age"] == "":
        break
    add_patient(filename, patient)


    

    

