num = int(input("Enter a number: "))

match num:
    case n if n > 0 and n % 2 == 0:
        print("عدد مثبت و زوج است")
    case n if n > 0 and n % 2 != 0:
        print("عدد مثبت و فرد است")
    case n if n < 0 and n % 2 == 0:
        print("عدد منفی و زوج است")
    case n if n < 0 and n % 2 != 0:
        print("عدد منفی و فرد است")
    case 0:
        print("عدد صفر است")
