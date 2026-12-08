planets = ["mercury","venus","earth","mars","jupiter","saturn","neptune","uranus"]  #comma seperates - can stpre int, float, boolean, list, dict, string, any var type
var1 = planets[5]


# change value
planets[3] = "Musk"
print(planets)


#delte a value from list (only know position)

del planets[4]


#delete value from list (only know value)
planets.remove("saturn")
print(planets)

#add stuff into list
planets.append("pluto") #adds to the end of the list

# #loop thru all values in the list
# for p in planets:   #loop + list (p can be anything)
#     print(p)



# #check if value exists in list

# #name: existence check:
# check = input("which planet do u want to check: ")
# if check in planets:
#     print(f"{check} is a planet")
# else:
#     print(f"{check} isnt a planet")




country = "SINGAPORE" # A string is a list of characters
# print(country[0])

#exercise 8: loop thru string using index 

for i in range(9):    #9 is hard coding, country may not always be 9 letters
    print(f"{i} : {country[i]}")    #i matches the position of the letters in "Singapore" eg. S -> 0

for i in range(len(country)):    # len finds the length 
        print(f"{i} : {country[i]}")    #i matches the position of the letters in "Singapore" eg. S -> 0

    



#------------------------------------------------------------
# Exercise 13: Loop through a List (index + value)
# Print each item with a 1-based index like "1) apple", "2) banana", ...
# Data:

fruits = ["apple", "banana", "cherry", "durian"]

for i in range(len(fruits)):
      print(f"{i + 1}) {fruits[i]} ")






