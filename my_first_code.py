my_name = "Nazmul Hasan"
print(len(my_name))
print(my_name[7])
print(my_name[7:12])
uni = 'bbw "Hochschule'
print(uni)
print(f"Mein Name ist {my_name}")
is_student = True
if is_student:
    print(f"{my_name} is a student.")
else:
    print(f"{my_name} is not a student.")
# numbers
# addition
money = 5
money += 3
print(f"I have {money} Euro.")
# subtraction
age = 30
age -= 27
print(f"I have {age} years left till I become 30.")
# multiplication
months = 2
weeks = months*4
print(f"There's only {weeks} weeks left till my German B1 exaam.")
# division
budget = money/7
print(f"I can use only {budget} Euro jeden Tag.")
# integer division
int_budget = money//7
print(f"I got some 1 Euro coins, I can only use {int_budget} jeden Tag.")
# remainder
remainder = money % 7
print(f"I will have {remainder} Euro left after each day.")
# typecasting like str(), int(), float(), bool()
gpa = 2.91
print(type(gpa))
gpa_int = int(gpa)
print(f"my gpa is higher than {gpa_int}")
age_float = float(age)
print(f"my age is not actually {age_float}, it's classified")
