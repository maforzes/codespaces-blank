Name = str(input("Ваше имя:"))
Weight = float(input("Вес в кг:"))
Height_in_cm = float(input("Рост в См:"))
Height_in_m = Height_in_cm/100
IMT = Weight/Height_in_m**2

TempC = float(input("Вы измерили температуру?"))
TempF = TempC*9/5+32 

print (f"{Name}, Ваш ИМТ= {IMT:.1f}. А температура = {TempF:.1f}. ")
if 18.5 <= IMT < 25: 
    print ("Нормальный ИМТ")
elif IMT < 18.5: 
    print ("дефицит массы")
else :
    print("лох толстый")