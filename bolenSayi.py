#girilen ededin pozitif nece dene boleni oldugunu hesablayan proqram
a=int(input("Xahis olunur ededi girin: "))

bolenSayi=0

for i in range(1,a+1):
    if a%i==0:
        bolenSayi+=1


print(f"{a} ededinin cemi pozitif bolen sayi {bolenSayi}-dir")





