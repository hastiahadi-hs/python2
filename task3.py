fruits = ["apple","banana","orange"]
search = input("Enter name of fruit: ")
match search:
    case fruit if search in fruits:
        print("fruit is in the list")
    case _ :
        print("fruit is not in the list")