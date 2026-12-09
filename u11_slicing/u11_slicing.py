#Slicing



#strings. list -> retroeve a subset of string or list

word = "SINGAPORE" #str -> list of characters

var2 = word[0:4] #up to, not including
print(var2)

var3 = word[3:6]
print(var3)

var4 = word[5:9]
print(var4)     


var5 = word[-1]  #last value, count from back
print(var5)


var6 = word[-4:]   #last 4, -4 to the end (blank)
print(var6)


#skip letters
var7 = word[0:9:2]   #same as [::2]  -> blank; from the start / the end

#reverse words
#check palindrome 
var8 = word[::-1]
print(var8)

#hannah, level, racecar -> palindromes

word = "racecar"
if word == word[::-1]:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")


#check that u have a vaild nric
#start w alphabet, 7 digits, end with a letter
#first: S,T,F,G     
#total length = 9 
#using while loop, validate for proper NRIC
#.isalpha() to check for alphabets
#.isdigit() to check numbers
#len()

# S1234567H
# S12345674
# 11234567H
# S12567H
# SSSSSSSSH
# 123456789

while True:
    nric = input("Enter an NRIC: ").upper()
    if len(nric) != 9:
        print("NRIC must be 9 characters long.")
    elif not nric[0].isalpha():
        print("NRIC must start with an alphabet.")
    elif not nric[0] in "STFG":   #["S", "T", "F", "G"]
        print("1st character must be S, T, F, or G")
    elif not nric[1:8].isdigit():
        print("NRIC 2nd to 8th digits must be numbers.")
    else:
        print("NRIC accepted")
        break



