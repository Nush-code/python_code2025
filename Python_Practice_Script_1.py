

score = input("Enter your score: ")
type_of_score = type(score)
programmer = "Anusha"
print(f"the format of score is {type_of_score}. this is designed by {programmer}")
try:
    score = float(score)
    if score>=90:
        print("A")
    elif score>=80:
        print("B")
    elif score>=70:
        print("C")
    elif score>=60:
        print("D")
    else:
        print("F")

except Exception as e:
    print(f"Invalid input format {e}")


    