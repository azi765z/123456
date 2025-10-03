a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))

if a > b:
    print(f"{a} katta {b} dan")
elif a < b:
    print(f"{a} kichik {b} dan")
else:
    print("Ikkala son teng")
    yosh = int(input("Yoshingizni kiriting: "))

    a = int(input("1-chi sonni kiriting: "))
b = int(input("2-chi sonni kiriting: "))

print(a > 0 and b > 0)
ism = input("Ismingizni kiriting: ")
yosh = int(input("Yoshingizni kiriting: "))

if ism == "Azizbek" and yosh >  13:
    print("Xush kelibsiz, Azizbek!")
else:
    print("Kirish sharti bajarilmadi")
a = float(input("Birinchi sonni kiriting: "))
b = float(input("Ikkinchi sonni kiriting: "))
c = float(input("Uchinchi sonni kiriting: "))

ortalacha = (a + b + c) / 3
print("O‘rtacha qiymat:", ortalacha)