name = input("Enter your name: ")
age = input("wie alt bist du? ")
print(f"your name is {name}, correct?")
print(f"du bist {age} jahre alt ja?")
# age ke int banaya neoa lagbe naile add korbe na number etar shathe
# ei jinish ta chaile first a input neoar shomoy int(input()) evabe korlei pore kora lagbe nah
age = int(age)
new_age = age + 1
print(f"tumi ei bochor {new_age} hoya jaba vai!")
