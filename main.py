togri_login = "admin"
togri_parol = "12345"

urinish = 3

while urinish > 0:
    login = input("Login: ")
    parol = input("Parol: ")

    if login == togri_login and parol == togri_parol:
        print("✅ Tizimga kirdingiz")
        break
    else:
        urinish -= 1
        print("❌ Xato ma'lumot")
        print("Qolgan urinish:", urinish)

if urinish == 0:
    print("🔒 Hisob bloklandi")
