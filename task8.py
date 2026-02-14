students = {"ali": 18, "fatemeh": 15, "sara": 19}
scores = students.values()
average = sum(scores) / len(scores)
print(average)
highest_score = max(students.values())
print(highest_score)
for name, score in students.items():
    if score < 10:
        print(f"اخطار: {name} نمره زیر 10 دارد: {score}")
        break
else:
    print("همه نمرات خوب هستند.")