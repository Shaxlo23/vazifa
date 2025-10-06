#1.Ikki son kiritib, ularning qaysi biri katta yoki kichikligini aniqlang

son1=int(input("birinchi sonni kiriting: "))
son2=int(input("ikkinchi sonni kiriting: "))
if son1 > son2:
    print("Birninchi son katta")
elif son1 < son2:
    print("Ikkinchi son katta")
else: 
    print("Ikkala son teng.")

#2.Foydalanuvchidan yosh olib, agar u 18 va undan katta bo‘lsa, "Balog‘at yoshiga yetgansiz" degan natijani ekranga chiqaring.

yosh=int(input("Yoshingizni kiriting: "))
if yosh < 18:
    print("Siz hali balog'at yoshida emassiz")
elif yosh >= 18:
    print("Siz balog'at yoshiga yetgansiz")

#3.Berilgan ikkita son musbat bo‘lsa, True, aks holda False chiqaruvchi dastur yozing.

son3=int(input("Son kiriting: "))
son4=int(input("Ikkinchi son kiriting: "))
if son1 < 0 and son2 < 0:
    print("True")
else:
    print("False")

# 4.Foydalanuvchidan ism va yosh so‘rab, agar uning ismi “Ali” bo‘lsa va yoshi 18 dan katta bo‘lsa, "Xush kelibsiz, Ali!" deb chiqaruvchi dastur yozing.

ism=input("Ism kiriting: ")
yosh1=int(input("Yoshingizni kiriting: "))
if ism == "Shahlo" and yosh <= 12:
    print("Xush kelibsiz, Shahlo!")
else:
    print("Kimsan?! Sani tanimayman!")

#5.Foydalanuvchidan uchta son olib, ularning o‘rtacha qiymatini hisoblaydigan va natijani chiqaradigan dastur yozing.
son5=float(input("Son kiriting: "))
son6=float(input("Son kiriting: "))
son7=float(input("Son kiriting: "))
ortalama=(son5+son6+son7) / 3
