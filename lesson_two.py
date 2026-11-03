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
elif 25 <= IMT < 29.9:
    print("избыточная масса")
else :
    print("ожирение")

if 35 <= TempC < 37 : 
    print("Нормальная температура")
elif 0 <= TempC < 35 : 
    print("гипотермия")
elif 37 <= TempC < 38 :
    print("субфебрильная температура")
elif 38 <= TempC < 39 :
    print("фебрильная температура")
elif 39 <= TempC < 41 :
    print("пиретическая температура")
else:
    print("гиперпиретическая температура")
