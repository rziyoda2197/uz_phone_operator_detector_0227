phone = input("Telefon raqamni kiriting: ")

if phone.startswith("+998"):
    phone = phone[4:]
elif phone.startswith("998"):
    phone = phone[3:]

if not phone.isdigit() or len(phone) != 9:
    print("Noto‘g‘ri raqam")
else:
    code = phone[:2]

    if code == "90" or code == "91":
        print("Operator: Beeline")

    elif code == "93" or code == "94" or code == "50":
        print("Operator: Ucell")

    elif code == "95" or code == "99":
        print("Operator: Uzmobile")

    elif code == "88" or code == "97":
        print("Operator: Mobiuz")

    elif code == "98":
        print("Operator: Perfectum")

    else:
        print("Operator: Noma'lum")

