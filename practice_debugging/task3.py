
# 2025 Sample– Task 4 [10]
# Open the file ROLLER.ipynb 
# Save the file as: TASK 4___.ipynb 
# The task is to identify and correct errors in program code so that the program works 
# according to the given rules. 

# The following program should check who can ride the roller coaster using the following rules: 
# • age over seven years 
# • age not more than 70 years 
# • height greater than 1.3 metres. 
# The program calculates the number of people who ride the roller coaster and the 
#     number rejected. The program finishes when an age of zero or a height of zero is input. 

# The number of people who ride the roller coaster and the number of people rejected are then printed out.
# There are several syntax errors and logic errors in the program. 

age = 0
height = float(0) 
rejected = 0 #8. rejected should be 0 not 100
rider = 0
age = int(input("Please enter your age "))  # 10. " at end of input sentence
height = float(input("Please enter your height ")) 
while age != 0 and height != 0:             #1. change <> to !=, 
    if age <= 7 or age > 70 or height <= 1.3:    #11. <7 to <=7 
        if age <= 7:  #9. age <=7 not just <7
            print("You are too young to ride") 
        if age > 70:    #5. change 90 to 70
            print("You are too old to ride") 
        if height <= 1.3:
            print("You are too short to ride") 
        rejected = rejected + 1    #4. Rejected should be +1 not -1
    else:    #2. else intended for the if
        print("You can ride the Roller Coaster") 
        rider = rider + 1     #3. Rider should be rider
    age = int(input("Please enter your age "))
    height = float(input("Please enter your height ")) 
print("Number of people rejected ", rejected)    #6. rider should be rejected
print("Number of riders ", rider)    #7 rejected should be rider


# Identify and correct the errors in the program so that it works 
# correctly according to the rules above.                                                                                                                                                                                   [10]
# Save your JupyterLab notebook for Task 4.




#  back up
# age = 0
# height = float(0) 
# rejected = 100
# rider = 0
# age = int(input("Please enter your age "))
# height = float(input("Please enter your height ")) 
# while age <> 0 and height != 0:
#     if age < 7 or age > 70 or height <= 1.3: 
#         if age < 7:
#             print("You are too young to ride") 
#         if age > 90:
#             print("You are too old to ride") 
#         if height <= 1.3:
#             print("You are too short to ride") 
#         rejected = rejected - 1
# else:
#         print("You can ride the Roller Coaster") 
#         rider = Rider + 1
#     age = int(input("Please enter your age "))
#     height = float(input("Please enter your height ")) 
# print("Number of people rejected ", rider) 
# print("Number of riders ", rejected)


# # Identify and correct the errors in the program so that it works 
# # correctly according to the rules above.                                                                                                                                                                                   [10]
# # Save your JupyterLab notebook for Task 4.