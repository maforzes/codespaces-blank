

def add_patient(patients, name, age):
    patient = {
        "name": name,
        "age": age
    }
    patients.append(patient)

print(f"Имя модуля: {__name__}")

if __name__ == "__main__":
    print("Я запущен напрямую!")