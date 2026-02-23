# Personal Bio Card - Perfect Alignment Version

name = "John Doe"
age = 20
course = "Python Programming"
college = "ABC University"
email = "john@example.com"

print("╔" + "═" * 32 + "╗")
print("║{:^32}║".format("STUDENT BIO CARD"))
print("╠" + "═" * 32 + "╣")
print("║ Name    : {:<21}║".format(name))
print("║ Age     : {:<21}║".format(str(age) + " years"))
print("║ Course  : {:<21}║".format(course))
print("║ College : {:<21}║".format(college))
print("║ Email   : {:<21}║".format(email))
print("╚" + "═" * 32 + "╝")