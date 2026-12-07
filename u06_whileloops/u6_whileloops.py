#while loop validation / inputvalidation -> python g3

# #count 0  to 9

# count = 0
# while count < 10:
#     print(count)
#     count = count + 1

# == INPUT VALIDATION ==
# we ask someone for age, want to check that age is between 1 to 100 



    #while true is a infinite loop, check that age entered is real num

while True:
    age = input("Enter your age: ")

    if not age.isdigit():
        print("You must enter a number")
        print("")
    elif int(age) < 1 or int(age) > 100:
        print("Your age must be between 1 and 100")
        print("")
    else:
        print("Age accepted")
        break