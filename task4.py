grades = [18, 15, 12, 10]
for g in grades:
    match g:
        case 18:
            print(f"{g} → Wonderful")
        case 15:
            print(f"{g} → Good")
        case 12:
            print(f"{g} → Acceptable")
        case 10:
            print(f"{g} → Weak")
        case _:
            print(f"{g} → Unknown grade")