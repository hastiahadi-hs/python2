day=input("Enter a day: ")
match day:
    case "شنبه":
        print("روز شنبه است")
    case "یکشنبه":
        print("روز یکشنبه است")
    case "دوشنبه":
            print("روز دوشنبه است")
    case "سه شنبه":
            print("روز سه شنبه است")
    case "چهارشنبه":
            print("روز چهارشنبه است")
    case "پنچشنبه":
            print("روز پنچشنبه است")
    case "جمعه":
            print("روز جمعه است")
    case _:
            print("روز وارد شده معتبر نیست")
