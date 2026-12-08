
# A school has a new computer network. 
# The following program allows students to create 
# a username and password to log onto the network.

# list_username = ["StudentNo1", "JaneJones", "ABC123"]
# username = input("Please enter a username: ")
# password = input("Please enter a password: ")

#======================================================
# Task 1.1
# Edit the program so that it checks to see 
# if the username entered exists in the list.
# If it does not exist in the list, it must store the username in the list.
# If it does exist in the list, the program must loop 
# until a username is entered that does not already exist in the list.
# [4]
#------------------------------------------------------

# list_username = ["StudentNo1", "JaneJones", "ABC123"]

# while True:
#     username = input("Please enter a username: ")
#     if username in list_username:
#         print("please use a username not in the list")
#     else:
#         print("username accepted")
#         list_username.append(username)
#         break
# print(list_username)
# password = input("Please enter a password: ")
    



#======================================================
# Edit your program so that it checks if the password:
# ·        contains at least one numerical character
# ·        is at least 8 characters in length

# The program should loop until the password 
# fulfils all the three requirements.

# Use suitable input and output messages.
# [6]
#--------------------------------------------------------

list_username = ["StudentNo1", "JaneJones", "ABC123"]

while True:
    username = input("Please enter a username: ")
    if username in list_username:
        print("this username already exists, please use another one")
    else:
        print("username accepted")
        list_username.append(username)
        break
print(f"this is the list of usernames: {list_username}")

while True:
    password = input("Please enter a password: ")
    if len(password) < 8:
        print("Password must be 8 characters long.")
    elif not "1" in password and "2" not in password and "3" not in password and "4" not in password and "5" not in password and "6" not in password and "7" not in password and "8" not in password and "9" not in password and "0" not in password:
        print("Password needs a number in it")
    else:
        print("Password accepted")
        break

print("")
print(f"Your username is {username} and your password is {password}")







