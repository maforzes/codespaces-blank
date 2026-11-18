def hospital_info(number , department, doctor):
    print(f"Больница номер {number}, Отделение {department}, Врач {doctor}" )


number = int(input("Номер больницы: "))
department = input("Отделение : ")
doctor = input("фамилия врача: ")

hospital_info(number, department, doctor)

temperature = float(input("измеренная температура: "))

def temperature_status(temperature):
    if temperature < 35 :
        status = "гипотермия"
    elif temperature < 37 :
        status = "норма"
    else :
        status = "лихорадка"
    return status
status = temperature_status(temperature)
print(f"Статус пациента: {status}")


medicine_paracetamol = {    
    "price": float(input("Парацетамол, Цена в рублях: ")),
    "quantity": int(input("количество: "))
}
medicine_ibuprofen = {
    "price": float(input("Ибупрофен, Цена в рублях: ")),
    "quantity": int(input("количество: "))
}



def total(price, quantity):
    return price * quantity

x = total(medicine_paracetamol["price"], medicine_paracetamol["quantity"])
y = total(medicine_ibuprofen["price"], medicine_ibuprofen["quantity"])
print(f"всего рублей стоить будет : {x+y}")

